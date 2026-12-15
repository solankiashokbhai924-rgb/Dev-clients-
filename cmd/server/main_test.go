package main

import (
	"context"
	"encoding/json"
	"net/http/httptest"
	"strings"
	"sync/atomic"
	"testing"
	"time"
)

type fake struct{ calls *int64 }

func (f fake) Complete(_ context.Context, _ string, _ []message) (string, error) {
	atomic.AddInt64(f.calls, 1)
	return "result", nil
}
func TestAgentAndChat(t *testing.T) {
	for _, tc := range []struct {
		mode  string
		calls int
	}{{"chat", 1}, {"agent", 4}} {
		var n int64
		out, err := run(context.Background(), fake{&n}, request{Mode: tc.mode, Messages: []message{{Role: "user", Content: "hello"}}})
		if err != nil || n != int64(tc.calls) || out.Answer != "result" {
			t.Fatalf("%s: %#v %v calls=%d", tc.mode, out, err, n)
		}
	}
}
func TestHandler(t *testing.T) {
	var n int64
	s := &server{token: "secret", origins: map[string]bool{}, provider: fake{&n}, slots: make(chan struct{}, 1)}
	for _, tc := range []struct {
		token, body, origin string
		status              int
	}{{"wrong", `{}`, "", 401}, {"secret", `{"mode":"chat","messages":[{"role":"user","content":"hi"}]}`, "", 200}, {"secret", `{"mode":"chat","messages":[{"role":"system","content":"hi"}]}`, "", 400}, {"secret", `{}`, "https://evil.example", 403}} {
		r := httptest.NewRequest("POST", "http://example.com/api/chat", strings.NewReader(tc.body))
		r.Header.Set("Authorization", "Bearer "+tc.token)
		r.Header.Set("Origin", tc.origin)
		w := httptest.NewRecorder()
		s.ServeHTTP(w, r)
		if w.Code != tc.status {
			t.Fatalf("got %d want %d: %s", w.Code, tc.status, w.Body.String())
		}
		if w.Code == 200 {
			var out response
			if json.Unmarshal(w.Body.Bytes(), &out) != nil || out.Answer != "result" {
				t.Fatal("bad response")
			}
		}
	}
}

func TestRateLimit(t *testing.T) {
	l := &rateLimit{max: 2, window: time.Hour}
	if !l.allow() || !l.allow() || l.allow() {
		t.Fatal("unexpected rate limit")
	}
}
func TestProviderDiscoveryAndTrailingJSON(t *testing.T) {
	var n int64
	s := &server{token: "secret", origins: map[string]bool{}, providers: map[string]provider{"gemini": fake{&n}}, slots: make(chan struct{}, 1)}
	r := httptest.NewRequest("GET", "http://example.com/api/providers", nil)
	r.Header.Set("Authorization", "Bearer secret")
	w := httptest.NewRecorder()
	s.ServeHTTP(w, r)
	if w.Code != 200 || !strings.Contains(w.Body.String(), "gemini") {
		t.Fatalf("provider discovery: %d %s", w.Code, w.Body.String())
	}
	r = httptest.NewRequest("POST", "http://example.com/api/chat", strings.NewReader(`{"mode":"chat","provider":"gemini","messages":[{"role":"user","content":"hi"}]} {}`))
	r.Header.Set("Authorization", "Bearer secret")
	w = httptest.NewRecorder()
	s.ServeHTTP(w, r)
	if w.Code != 400 {
		t.Fatalf("trailing JSON accepted: %d", w.Code)
	}
}

func TestStreamingProgressAndResult(t *testing.T) {
	var n int64
	s := &server{token: "secret", origins: map[string]bool{}, providers: map[string]provider{"openai": fake{&n}}, slots: make(chan struct{}, 1)}
	r := httptest.NewRequest("POST", "http://example.com/api/chat/stream", strings.NewReader(`{"mode":"agent","provider":"openai","messages":[{"role":"user","content":"hi"}]}`))
	r.Header.Set("Authorization", "Bearer secret")
	w := httptest.NewRecorder()
	s.ServeHTTP(w, r)
	if w.Code != 200 || !strings.HasPrefix(w.Header().Get("Content-Type"), "text/event-stream") {
		t.Fatalf("unexpected response: %d %s", w.Code, w.Body.String())
	}
	body := w.Body.String()
	last := -1
	for _, v := range []string{`"stage":"Planner"`, `"stage":"Specialists"`, `"stage":"Reviewer"`, `event: result`, `"answer":"result"`} {
		i := strings.Index(body, v)
		if i <= last {
			t.Fatalf("missing or out-of-order %q in %s", v, body)
		}
		last = i
	}
	if n != 4 {
		t.Fatalf("got %d calls", n)
	}
}
func TestStreamRejectsUnauthorizedBeforeHeaders(t *testing.T) {
	s := &server{token: "secret", slots: make(chan struct{}, 1)}
	r := httptest.NewRequest("POST", "http://example.com/api/chat/stream", strings.NewReader(`{}`))
	w := httptest.NewRecorder()
	s.ServeHTTP(w, r)
	if w.Code != 401 || strings.Contains(w.Body.String(), "event:") {
		t.Fatal("unauthorized stream was started")
	}
}

type concurrentFake struct {
	arrived chan struct{}
	release chan struct{}
}

func (f concurrentFake) Complete(ctx context.Context, system string, _ []message) (string, error) {
	if strings.Contains(system, "specialist") {
		f.arrived <- struct{}{}
		select {
		case <-f.release:
		case <-ctx.Done():
			return "", ctx.Err()
		}
	}
	return "ok", nil
}
func TestSpecialistsRunInParallel(t *testing.T) {
	p := concurrentFake{arrived: make(chan struct{}, 2), release: make(chan struct{})}
	done := make(chan error, 1)
	go func() {
		_, err := run(context.Background(), p, request{Mode: "agent", Messages: []message{{Role: "user", Content: "hi"}}})
		done <- err
	}()
	for i := 0; i < 2; i++ {
		select {
		case <-p.arrived:
		case <-time.After(time.Second):
			close(p.release)
			t.Fatal("specialists did not start concurrently")
		}
	}
	close(p.release)
	select {
	case err := <-done:
		if err != nil {
			t.Fatal(err)
		}
	case <-time.After(time.Second):
		t.Fatal("agent did not finish")
	}
}

type captureProvider struct{ messages []message }

func (p *captureProvider) Complete(_ context.Context, _ string, m []message) (string, error) {
	p.messages = m
	return "ok", nil
}
func TestExplicitCalculatorInPrompt(t *testing.T) {
	p := &captureProvider{}
	s := &server{token: "secret", providers: map[string]provider{"openai": p}, slots: make(chan struct{}, 1)}
	call := func(expr string) *httptest.ResponseRecorder {
		body, _ := json.Marshal(request{Mode: "chat", Provider: "openai", Calculator: expr, Messages: []message{{Role: "user", Content: "calculate"}}})
		r := httptest.NewRequest("POST", "http://example.com/api/chat", strings.NewReader(string(body)))
		r.Header.Set("Authorization", "Bearer secret")
		w := httptest.NewRecorder()
		s.ServeHTTP(w, r)
		return w
	}
	if w := call("(2+3)*4"); w.Code != 200 || !strings.Contains(p.messages[0].Content, "(2+3)*4 = 20") {
		t.Fatalf("bad calculation: %d %+v", w.Code, p.messages)
	}
	if w := call("dangerous()"); w.Code != 400 {
		t.Fatalf("unsafe expression accepted: %d", w.Code)
	}
}
