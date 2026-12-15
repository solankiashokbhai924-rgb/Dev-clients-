package main

import (
	"crypto/sha256"
	"encoding/hex"
	"encoding/json"
	"net/http/httptest"
	"strings"
	"sync"
	"sync/atomic"
	"testing"
	"time"
)

func configFor(t *testing.T, limits ...int) (string, []string) {
	t.Helper()
	var configs []accountConfig
	var tokens []string
	for i, n := range limits {
		token := strings.Repeat(string(rune('a'+i)), 40)
		sum := sha256.Sum256([]byte(token))
		tokens = append(tokens, token)
		configs = append(configs, accountConfig{ID: string(rune('a' + i)), TokenSHA256: hex.EncodeToString(sum[:]), CreditsPerHour: n})
	}
	b, err := json.Marshal(configs)
	if err != nil {
		t.Fatal(err)
	}
	return string(b), tokens
}
func TestAccountsAuthentication(t *testing.T) {
	raw, tokens := configFor(t, 2, 4)
	users, err := loadAccounts(raw)
	if err != nil {
		t.Fatal(err)
	}
	if users.authenticate(tokens[0]) == nil || users.authenticate(tokens[1]) == nil || users.authenticate(strings.Repeat("x", 40)) != nil || users.authenticate("") != nil {
		t.Fatal("incorrect credential handling")
	}
	if users.authenticate(tokens[0]).id == users.authenticate(tokens[1]).id {
		t.Fatal("identities not isolated")
	}
}
func TestAccountConfigValidation(t *testing.T) {
	raw, _ := configFor(t, 4)
	for _, bad := range []string{"[]", raw + "{}", `[{"id":"a","token_sha256":"00","credits_per_hour":2}]`, `[{"id":"x","token_sha256":"x","credits_per_hour":0}]`, `[{"id":"x","unknown":1}]`} {
		if _, err := loadAccounts(bad); err == nil {
			t.Fatalf("accepted %q", bad)
		}
	}
	var a []accountConfig
	json.Unmarshal([]byte(raw), &a)
	a = append(a, a[0])
	b, _ := json.Marshal(a)
	if _, err := loadAccounts(string(b)); err == nil {
		t.Fatal("duplicate accepted")
	}
}
func TestAccountQuotaAtomic(t *testing.T) {
	a := &account{credits: 10}
	var n atomic.Int32
	var wg sync.WaitGroup
	for i := 0; i < 100; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			if a.reserve(1, time.Now()) {
				n.Add(1)
			}
		}()
	}
	wg.Wait()
	if n.Load() != 10 {
		t.Fatalf("granted %d", n.Load())
	}
	if !a.reserve(4, time.Now().Add(time.Hour+time.Second)) {
		t.Fatal("window not reset")
	}
}
func TestAccountsAreIndependentAndChargeAgent(t *testing.T) {
	raw, tokens := configFor(t, 4, 1)
	users, _ := loadAccounts(raw)
	var n int64
	s := &server{accounts: users, providers: map[string]provider{"openai": fake{&n}}, slots: make(chan struct{}, 1)}
	call := func(token, mode string) int {
		r := httptest.NewRequest("POST", "http://example.com/api/chat", strings.NewReader(`{"mode":"`+mode+`","provider":"openai","messages":[{"role":"user","content":"hello"}]}`))
		r.Header.Set("Authorization", "Bearer "+token)
		w := httptest.NewRecorder()
		s.ServeHTTP(w, r)
		return w.Code
	}
	if call(tokens[0], "agent") != 200 || call(tokens[0], "chat") != 429 || call(tokens[1], "chat") != 200 || call(tokens[1], "chat") != 429 || call(strings.Repeat("x", 40), "chat") != 401 {
		t.Fatal("unexpected quota behavior")
	}
}
