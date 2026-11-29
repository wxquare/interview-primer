package main

import (
	"fmt"
	"sync"
)

type DiningPhilosophers struct {
	forks [5]sync.Mutex
}

func NewDiningPhilosophers() *DiningPhilosophers {
	return &DiningPhilosophers{}
}

func (d *DiningPhilosophers) WantsToEat(
	philosopher int,
	pickLeftFork func(),
	pickRightFork func(),
	eat func(),
	putLeftFork func(),
	putRightFork func(),
) {
	left := philosopher
	right := (philosopher + 1) % 5

	if philosopher%2 == 0 {
		d.forks[left].Lock()
		d.forks[right].Lock()
	} else {
		d.forks[right].Lock()
		d.forks[left].Lock()
	}

	pickLeftFork()
	pickRightFork()
	eat()
	putLeftFork()
	putRightFork()

	if philosopher%2 == 0 {
		d.forks[right].Unlock()
		d.forks[left].Unlock()
	} else {
		d.forks[left].Unlock()
		d.forks[right].Unlock()
	}
}

func main() {
	dp := NewDiningPhilosophers()
	rounds := 2 // 每位哲学家进餐次数

	var wg sync.WaitGroup
	var logMu sync.Mutex

	logAction := func(msg string) {
		logMu.Lock()
		defer logMu.Unlock()
		fmt.Println(msg)
	}

	for p := 0; p < 5; p++ {
		wg.Add(1)
		go func(id int) {
			defer wg.Done()
			leftFork := id
			rightFork := (id + 1) % 5

			for r := 0; r < rounds; r++ {
				dp.WantsToEat(
					id,
					func() { logAction(fmt.Sprintf("哲学家 %d 拿起左叉 %d", id, leftFork)) },
					func() { logAction(fmt.Sprintf("哲学家 %d 拿起右叉 %d", id, rightFork)) },
					func() { logAction(fmt.Sprintf("哲学家 %d 正在进餐 (第 %d 次)", id, r+1)) },
					func() { logAction(fmt.Sprintf("哲学家 %d 放下左叉 %d", id, leftFork)) },
					func() { logAction(fmt.Sprintf("哲学家 %d 放下右叉 %d", id, rightFork)) },
				)
			}
		}(p)
	}

	wg.Wait()
	fmt.Println("所有哲学家均已完成进餐，无死锁。")
}
