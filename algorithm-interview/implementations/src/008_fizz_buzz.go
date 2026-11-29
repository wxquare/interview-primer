package main

import (
	"fmt"
	"strings"
	"sync"
)

type FizzBuzz struct {
	n          int32
	fizzCh     chan struct{}
	buzzCh     chan struct{}
	fizzBuzzCh chan struct{}
	numCh      chan struct{}
	doneCh     chan struct{}
}

func NewFizzBuzz(n int32) *FizzBuzz {
	return &FizzBuzz{
		n:          n,
		fizzCh:     make(chan struct{}, 1),
		buzzCh:     make(chan struct{}, 1),
		fizzBuzzCh: make(chan struct{}, 1),
		numCh:      make(chan struct{}, 1),
		doneCh:     make(chan struct{}, 1),
	}

}

func (fb *FizzBuzz) Fizz(printFizz func()) {
	for {
		select {
		case <-fb.fizzCh:
			printFizz()
			fb.numCh <- struct{}{}
		case <-fb.doneCh:
			return
		}
	}
}

func (fb *FizzBuzz) Buzz(printBuzz func()) {
	for {
		select {
		case <-fb.buzzCh:
			printBuzz()
			fb.numCh <- struct{}{}
		case <-fb.doneCh:
			return
		}
	}
}

func (fb *FizzBuzz) FizzBuzz(printFizzBuzz func()) {
	for {
		select {
		case <-fb.fizzBuzzCh:
			printFizzBuzz()
			fb.numCh <- struct{}{}
		case <-fb.doneCh:
			return
		}
	}
}

func (fb *FizzBuzz) Number(printNumber func(int32)) {
	defer close(fb.doneCh)
	for i := 0; i <= int(fb.n); i++ {
		switch {
		case i%15 == 0:
			fb.fizzBuzzCh <- struct{}{}
			<-fb.numCh
		case i%3 == 0:
			fb.fizzCh <- struct{}{}
			<-fb.numCh
		case i%5 == 0:
			fb.buzzCh <- struct{}{}
			<-fb.numCh
		default:
			printNumber(int32(i))
		}
	}
}

func main() {
	var n int32 = 15
	fb := NewFizzBuzz(n)

	var outMu sync.Mutex
	var outputs []string

	appendOutput := func(s string) {
		outMu.Lock()
		defer outMu.Unlock()
		outputs = append(outputs, s)
	}

	var wg sync.WaitGroup
	wg.Add(4)

	go func() {
		defer wg.Done()
		fb.Fizz(func() { appendOutput("fizz") })
	}()

	go func() {
		defer wg.Done()
		fb.Buzz(func() { appendOutput("buzz") })
	}()

	go func() {
		defer wg.Done()
		fb.FizzBuzz(func() { appendOutput("fizzbuzz") })
	}()

	go func() {
		defer wg.Done()
		fb.Number(func(x int32) { appendOutput(fmt.Sprintf("%d", x)) })
	}()

	wg.Wait()
	fmt.Println(strings.Join(outputs, ", "))
}
