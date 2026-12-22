package main

import (
	"fmt"
	"math/rand"
	"sync"
	"time"
)

type H2O struct {
	hCh   chan struct{}
	oCh   chan struct{}
	count int
	mu    sync.Mutex
}

func NewH2O() *H2O {
	h := &H2O{
		hCh: make(chan struct{}, 2),
		oCh: make(chan struct{}, 1),
	}
	h.hCh <- struct{}{}
	h.hCh <- struct{}{}
	h.oCh <- struct{}{}
	return h
}

func (h *H2O) finisheOne() {
	h.mu.Lock()
	defer h.mu.Unlock()
	h.count++
	if h.count == 3 {
		h.count = 0
		h.hCh <- struct{}{}
		h.hCh <- struct{}{}
		h.oCh <- struct{}{}
	}
}

func (h *H2O) Hydrogen() {
	<-h.hCh
	time.Sleep(time.Duration(rand.Intn(20)) * time.Millisecond)
	fmt.Print("H")
	h.finisheOne()
}

func (h *H2O) Oxygen() {
	<-h.oCh
	time.Sleep(time.Duration(rand.Intn(20)) * time.Millisecond)
	fmt.Print("O")
	h.finisheOne()
}

func main() {
	var n int = 3
	var wg sync.WaitGroup
	wg.Add(3 * n) // 3 * n goroutine

	h := NewH2O()

	for i := 0; i < 2*n; i++ {
		go func() {
			defer wg.Done()
			h.Hydrogen()
		}()
	}

	for i := 0; i < n; i++ {
		go func() {
			defer wg.Done()
			h.Oxygen()
		}()
	}
	wg.Wait()
	fmt.Println()
}
