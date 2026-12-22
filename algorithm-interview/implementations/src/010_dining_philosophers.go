package main

import (
	"fmt"
	"sync"
)

type DiningPhilosophers struct {
	forks [5]sync.Mutex
}

func (dp *DiningPhilosophers) wantsToEat(
	philosopher int,
	pickLeftFork, pickRightFork, eat, putLeftFork, putRightFork func(),
) {
	left := philosopher
	right := (philosopher + 1) % 5
	first, second := left, right
	if philosopher%2 != 0 {
		first, second = right, left
	}
	dp.forks[first].Lock()
	dp.forks[second].Lock()

	pickLeftFork()
	pickRightFork()
	eat()
	putLeftFork()
	putRightFork()

	dp.forks[second].Unlock()
	dp.forks[first].Unlock()
}

func main() {
	dp := &DiningPhilosophers{}
	var wg sync.WaitGroup
	var printMu sync.Mutex
	var forkState [5]bool // 检测叉子是否被重复占用
	var forkMu [5]sync.Mutex

	logMsg := func(msg string) {
		printMu.Lock()
		defer printMu.Unlock()
		fmt.Println(msg)
	}
	acquireFork := func(phil, forkID int, side string) {
		forkMu[forkID].Lock()
		if forkState[forkID] {
			forkMu[forkID].Unlock()
			panic(fmt.Sprintf("冲突：哲学家 %d 在叉子 %d 已被占用时拿取了它", phil, forkID))
		}
		forkState[forkID] = true
		forkMu[forkID].Unlock()
		logMsg(fmt.Sprintf("哲学家 %d 拿起%s叉子 (叉子 %d)", phil, side, forkID))
	}
	releaseFork := func(phil, forkID int, side string) {
		forkMu[forkID].Lock()
		if !forkState[forkID] {
			forkMu[forkID].Unlock()
			panic(fmt.Sprintf("冲突：哲学家 %d 尝试放下未被占用的叉子 %d", phil, forkID))
		}
		forkState[forkID] = false
		forkMu[forkID].Unlock()
		logMsg(fmt.Sprintf("哲学家 %d 放下%s叉子 (叉子 %d)", phil, side, forkID))
	}

	const rounds = 20
	for p := 0; p < 5; p++ {
		wg.Add(1)
		go func(phil int) {
			defer wg.Done()
			leftFork, rightFork := phil, (phil+1)%5
			for r := 0; r < rounds; r++ {
				dp.wantsToEat(phil,
					func() { acquireFork(phil, leftFork, "左") },
					func() { acquireFork(phil, rightFork, "右") },
					func() { logMsg(fmt.Sprintf("哲学家 %d 正在进餐 (第 %d 次)", phil, r+1)) },
					func() { releaseFork(phil, leftFork, "左") },
					func() { releaseFork(phil, rightFork, "右") },
				)
			}
		}(p)
	}
	wg.Wait()
	fmt.Printf("测试完成：5 位哲学家各进餐 %d 次，无死锁且无叉子冲突。\n", rounds)
}
