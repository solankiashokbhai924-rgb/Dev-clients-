package main

import (
	"context"
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
)

func TestAnthropicRequest(t *testing.T) {
	ts := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Header.Get("x-api-key") != "test-key" || r.Header.Get("anthropic-version") == "" {
			t.Error("headers missing")
		}
		var payload map[string]any
		if json.NewDecoder(r.Body).Decode(&payload) != nil || payload["system"] != "instructions" {
			t.Error("bad body")
		}
		w.Write([]byte(`{"content":[{"type":"text","text":"hello"}]}`))
	}))
	defer ts.Close()
	p := anthropic{key: "test-key", model: "test", url: ts.URL, client: ts.Client()}
	result, err := p.Complete(context.Background(), "instructions", []message{{Role: "user", Content: "test"}})
	if err != nil || result != "hello" {
		t.Fatalf("%q %v", result, err)
	}
}
func TestGeminiRequest(t *testing.T) {
	ts := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Header.Get("x-goog-api-key") != "test-key" || !strings.HasSuffix(r.URL.Path, "/test:generateContent") {
			t.Error("bad request")
		}
		var body struct {
			Contents []struct {
				Role string `json:"role"`
			} `json:"contents"`
		}
		if json.NewDecoder(r.Body).Decode(&body) != nil || len(body.Contents) != 2 || body.Contents[1].Role != "model" {
			t.Error("bad roles")
		}
		w.Write([]byte(`{"candidates":[{"content":{"parts":[{"text":"hello"}]}}]}`))
	}))
	defer ts.Close()
	p := gemini{key: "test-key", model: "test", url: ts.URL + "/", client: ts.Client()}
	result, err := p.Complete(context.Background(), "instructions", []message{{Role: "user", Content: "hi"}, {Role: "assistant", Content: "there"}})
	if err != nil || result != "hello" {
		t.Fatalf("%q %v", result, err)
	}
}
func TestProviderErrors(t *testing.T) {
	ts := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) { http.Error(w, "secret body", 500) }))
	defer ts.Close()
	p := anthropic{key: "test", url: ts.URL, client: ts.Client()}
	_, err := p.Complete(context.Background(), "", nil)
	if err == nil || strings.Contains(err.Error(), "secret body") {
		t.Fatal("error should not expose provider body")
	}
}
func TestOpenAIRequest(t *testing.T) {
	ts := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		if r.Header.Get("Authorization") != "Bearer test-key" {
			t.Error("missing authorization")
		}
		var body struct {
			Messages []message `json:"messages"`
		}
		if json.NewDecoder(r.Body).Decode(&body) != nil || len(body.Messages) != 2 || body.Messages[0].Role != "system" {
			t.Error("bad messages")
		}
		w.Write([]byte(`{"choices":[{"message":{"role":"assistant","content":"hello"}}]}`))
	}))
	defer ts.Close()
	p := openAI{key: "test-key", model: "test", url: ts.URL, client: ts.Client()}
	got, err := p.Complete(context.Background(), "instructions", []message{{Role: "user", Content: "hi"}})
	if err != nil || got != "hello" {
		t.Fatalf("%q %v", got, err)
	}
}
