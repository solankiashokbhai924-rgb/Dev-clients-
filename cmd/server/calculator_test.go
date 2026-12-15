package main

import (
	"math"
	"strings"
	"testing"
)

func TestCalculator(t *testing.T) {
	for _, tc := range []struct {
		input string
		want  float64
	}{{"1+2*3", 7}, {"(120*1.18)/3", 47.2}, {"-2.5 + +0.5", -2}, {"1e3/2", 500}} {
		got, err := calculate(tc.input)
		if err != nil || math.Abs(got-tc.want) > 1e-9 {
			t.Fatalf("%s: %v %v", tc.input, got, err)
		}
	}
}
func TestCalculatorRejectsUnsafeAndInvalid(t *testing.T) {
	for _, s := range []string{"", "1/0", "1<<100", "os.Exit(0)", "foo", "1e300 * 1e300", "1; foo()", strings.Repeat("(", 40) + "1" + strings.Repeat(")", 40), strings.Repeat("1", 257)} {
		if _, err := calculate(s); err == nil {
			t.Fatalf("accepted %q", s)
		}
	}
}
