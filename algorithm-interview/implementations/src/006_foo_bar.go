// 题目：交替打印 FooBar
//
// 两个 Goroutine 分别执行 Foo 和 Bar，各调用对应的打印函数 n 次，
// 要求按 foo、bar 的顺序交替输出，共输出 n 组。
package main

import (
	"fmt"
	"sync"
)

type FooBar struct {
	n     int
	fooCh chan struct{}
	barCh chan struct{}
}

func NewFooBar(n int) *FooBar {
	fb := &FooBar{
		n:     n,
		fooCh: make(chan struct{}, 1),
		barCh: make(chan struct{}, 1),
	}
	fb.fooCh <- struct{}{}
	return fb
}

func (fb *FooBar) Foo(printFoo func()) {
	for i := 0; i < fb.n; i++ {
		<-fb.fooCh
		printFoo()
		fb.barCh <- struct{}{}
	}
}

func (fb *FooBar) Bar(printBar func()) {
	for i := 0; i < fb.n; i++ {
		<-fb.barCh
		printBar()
		fb.fooCh <- struct{}{}
	}
}

func main() {
	const n = 5
	fb := NewFooBar(n)
	var wg sync.WaitGroup
	wg.Add(2)
	go func() {
		defer wg.Done()
		fb.Foo(func() { fmt.Print("foo") })
	}()
	go func() {
		defer wg.Done()
		fb.Bar(func() { fmt.Print("bar") })
	}()
	wg.Wait()
	fmt.Println()
}
