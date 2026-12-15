package main

import (
	"crypto/sha256"
	"crypto/subtle"
	"encoding/hex"
	"encoding/json"
	"errors"
	"io"
	"strings"
	"sync"
	"time"
)

// Accounts are administrator-provisioned bearer tokens, not self-service logins.
// Only SHA-256 digests of high-entropy random tokens should be configured.
type accountConfig struct {
	ID             string `json:"id"`
	TokenSHA256    string `json:"token_sha256"`
	CreditsPerHour int    `json:"credits_per_hour"`
}
type account struct {
	id            string
	hash          [sha256.Size]byte
	mu            sync.Mutex
	start         time.Time
	used, credits int
}
type accounts struct{ entries []*account }

func loadAccounts(raw string) (*accounts, error) {
	if len(raw) > 512*1024 {
		return nil, errors.New("account configuration too large")
	}
	var cfg []accountConfig
	d := json.NewDecoder(strings.NewReader(raw))
	d.DisallowUnknownFields()
	if d.Decode(&cfg) != nil {
		return nil, errors.New("invalid account configuration")
	}
	if d.Decode(&struct{}{}) != io.EOF {
		return nil, errors.New("invalid account configuration")
	}
	if len(cfg) == 0 || len(cfg) > 1000 {
		return nil, errors.New("configure between 1 and 1000 accounts")
	}
	result := &accounts{}
	ids := map[string]bool{}
	hashes := map[[sha256.Size]byte]bool{}
	for _, item := range cfg {
		id := strings.TrimSpace(item.ID)
		if id == "" || len(id) > 64 || ids[id] || item.CreditsPerHour < 1 || item.CreditsPerHour > 100000 {
			return nil, errors.New("invalid account configuration")
		}
		b, err := hex.DecodeString(item.TokenSHA256)
		if err != nil || len(b) != sha256.Size {
			return nil, errors.New("invalid token digest")
		}
		var hash [sha256.Size]byte
		copy(hash[:], b)
		if hashes[hash] {
			return nil, errors.New("duplicate token digest")
		}
		ids[id] = true
		hashes[hash] = true
		result.entries = append(result.entries, &account{id: id, hash: hash, credits: item.CreditsPerHour})
	}
	return result, nil
}
func (a *accounts) authenticate(token string) *account {
	if len(token) < 32 || len(token) > 256 {
		return nil
	}
	digest := sha256.Sum256([]byte(token))
	var found *account
	for _, entry := range a.entries {
		if subtle.ConstantTimeCompare(digest[:], entry.hash[:]) == 1 {
			found = entry
		}
	}
	return found
}
func (a *account) reserve(cost int, now time.Time) bool {
	a.mu.Lock()
	defer a.mu.Unlock()
	if a.start.IsZero() || now.Sub(a.start) >= time.Hour {
		a.start = now
		a.used = 0
	}
	if cost <= 0 || cost > a.credits-a.used {
		return false
	}
	a.used += cost
	return true
}
func localAccount(token string) *accounts {
	digest := sha256.Sum256([]byte(token))
	return &accounts{entries: []*account{{id: "local", hash: digest, credits: 80}}}
}
