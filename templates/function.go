// CPT JSON
package main

import (
	"encoding/json"
	"fmt"
	"io"
	"os"
	"reflect"
)

func solution(matrix [][]int, target int) bool {
	for _, row := range matrix {
		for _, x := range row {
			if x == target {
				return true
			}
		}
	}
	return false
}

// Local runner
func debug(a ...any) { fmt.Fprintln(os.Stderr, a...) }
func main() {
	f := reflect.ValueOf(solution)
	dec := json.NewDecoder(os.Stdin)
	for i := 1; ; i++ {
		var raw []json.RawMessage
		err := dec.Decode(&raw)
		if err == io.EOF {
			return
		}
		if err != nil {
			panic(err)
		}
		if len(raw) != f.Type().NumIn() {
			panic("Wrong number of arguments")
		}
		args := make([]reflect.Value, len(raw))
		for j, x := range raw {
			v := reflect.New(f.Type().In(j))
			if err := json.Unmarshal(x, v.Interface()); err != nil {
				panic(err)
			}
			args[j] = v.Elem()
		}
		result := f.Call(args)[0].Interface()
		b, err := json.Marshal(result)
		if err != nil {
			panic(err)
		}
		fmt.Printf("Case %d: %s\n", i, b)
	}
}
