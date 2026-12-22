package main

import (
	"fmt"
	"sync"
)

type FooBar struct {
	n     int // count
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
	var n int = 5
	fb := NewFooBar(n)

	var wg sync.WaitGroup
	wg.Add(2)

	go func() {
		defer wg.Done()
		fb.Foo(func() { fmt.Print("Foo") })
	}()

	go func() {
		defer wg.Done()
		fb.Bar(func() { fmt.Print("Bar") })
	}()
	wg.Wait()
}
