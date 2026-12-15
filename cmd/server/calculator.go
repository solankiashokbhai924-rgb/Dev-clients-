package main

import (
	"errors"
	"go/ast"
	"go/parser"
	"go/token"
	"math"
	"strconv"
	"strings"
)

// calculate accepts arithmetic only. It cannot call functions, read files or execute code.
func calculate(input string) (float64, error) {
	if strings.TrimSpace(input) == "" || len(input) > 256 {
		return 0, errors.New("invalid expression length")
	}
	tree, err := parser.ParseExpr(input)
	if err != nil {
		return 0, errors.New("invalid expression")
	}
	var eval func(ast.Expr, int) (float64, error)
	eval = func(node ast.Expr, depth int) (float64, error) {
		if depth > 32 {
			return 0, errors.New("expression too deep")
		}
		var v float64
		switch x := node.(type) {
		case *ast.ParenExpr:
			return eval(x.X, depth+1)
		case *ast.BasicLit:
			if x.Kind != token.INT && x.Kind != token.FLOAT {
				return 0, errors.New("only numeric literals are allowed")
			}
			n, e := strconv.ParseFloat(x.Value, 64)
			if e != nil {
				return 0, errors.New("invalid number")
			}
			v = n
		case *ast.UnaryExpr:
			n, e := eval(x.X, depth+1)
			if e != nil {
				return 0, e
			}
			switch x.Op {
			case token.ADD:
				v = n
			case token.SUB:
				v = -n
			default:
				return 0, errors.New("invalid operator")
			}
		case *ast.BinaryExpr:
			a, e := eval(x.X, depth+1)
			if e != nil {
				return 0, e
			}
			b, e := eval(x.Y, depth+1)
			if e != nil {
				return 0, e
			}
			switch x.Op {
			case token.ADD:
				v = a + b
			case token.SUB:
				v = a - b
			case token.MUL:
				v = a * b
			case token.QUO:
				if b == 0 {
					return 0, errors.New("division by zero")
				}
				v = a / b
			default:
				return 0, errors.New("invalid operator")
			}
		default:
			return 0, errors.New("unsupported expression")
		}
		if math.IsNaN(v) || math.IsInf(v, 0) {
			return 0, errors.New("result is not finite")
		}
		return v, nil
	}
	return eval(tree, 0)
}
