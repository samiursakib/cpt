package main

import (
	"bufio"
	"fmt"
	"os"
)

var in = bufio.NewReader(os.Stdin)
var out = bufio.NewWriter(os.Stdout)

func debug(args ...any) { fmt.Fprintln(os.Stderr, args...) }
func read[T any]() T {
	var x T
	if _, err := fmt.Fscan(in, &x); err != nil {
		panic(err)
	}
	return x
}
func vec[T any](n int) []T {
	a := make([]T, n)
	for i := range a {
		a[i] = read[T]()
	}
	return a
}
func main() {
	defer out.Flush()
	// Write solution here
}
