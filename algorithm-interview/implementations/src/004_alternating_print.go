// 题目：两个 Goroutine 交替打印 1–10
//
// 使用两个 Goroutine 按顺序交替打印数字：一个打印奇数，另一个打印偶数。
// 通过 channel 传递执行权，并等待两个 Goroutine 完成后退出。
package main

import (
	"fmt"
	"sync"
)

func main() {
	oddTurn := make(chan struct{})
	evenTurn := make(chan struct{})
	var wg sync.WaitGroup
	wg.Add(2)

	go func() {
		defer wg.Done()
		for i := 1; i <= 9; i += 2 {
			<-oddTurn
			fmt.Println(i)
			evenTurn <- struct{}{}
		}
	}()

	go func() {
		defer wg.Done()
		for i := 2; i <= 10; i += 2 {
			<-evenTurn
			fmt.Println(i)
			if i < 10 {
				oddTurn <- struct{}{}
			}
		}
	}()

	oddTurn <- struct{}{}
	wg.Wait()
}
