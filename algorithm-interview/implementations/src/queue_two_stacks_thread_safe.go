// 题目：使用两个栈实现支持多生产者、多消费者的线程安全 FIFO 队列。
// 要求：Push 关闭后返回 false；TryPop 为空时立即返回 false；WaitPop 为空时
// 阻塞，关闭并排空后返回 false；Close 可重复调用，并唤醒所有等待者。
// 使用 sync.Mutex 和 sync.Cond 保护两个栈，只有输出栈为空时才整体搬运。
// Push 与 Pop 摊还 O(1)，单次搬运 O(n)，空间 O(n)，不计锁竞争和等待时间。
// 元素类型为 int；必须通过构造函数创建，初始化后不可复制队列。
// 运行（仓库根目录）：go run -race algorithm-interview/implementations/src/queue_two_stacks_thread_safe.go
package main

import (
	"fmt"
	"sync"
)

type ThreadSafeQueueTwoStacks struct {
	in, out []int
	mu      sync.Mutex
	cv      *sync.Cond
	closed  bool
}

func NewThreadSafeQueueTwoStacks() *ThreadSafeQueueTwoStacks {
	q := &ThreadSafeQueueTwoStacks{}
	q.cv = sync.NewCond(&q.mu)
	return q
}

func (q *ThreadSafeQueueTwoStacks) Push(value int) bool {
	q.mu.Lock()
	defer q.mu.Unlock()
	if q.closed {
		return false
	}
	q.in = append(q.in, value)
	q.cv.Signal()
	return true
}

// 调用方必须持有 mu；清零已移除的槽位，避免保留引用。
func (q *ThreadSafeQueueTwoStacks) popLocked() (int, bool) {
	const zero = 0
	if len(q.out) == 0 {
		for len(q.in) > 0 {
			i := len(q.in) - 1
			q.out = append(q.out, q.in[i])
			q.in[i] = zero
			q.in = q.in[:i]
		}
	}
	if len(q.out) == 0 {
		return zero, false
	}
	i := len(q.out) - 1
	value := q.out[i]
	q.out[i] = zero
	q.out = q.out[:i]
	return value, true
}

func (q *ThreadSafeQueueTwoStacks) TryPop() (int, bool) {
	q.mu.Lock()
	defer q.mu.Unlock()
	return q.popLocked()
}

func (q *ThreadSafeQueueTwoStacks) WaitPop() (int, bool) {
	q.mu.Lock()
	defer q.mu.Unlock()
	for !q.closed && len(q.in) == 0 && len(q.out) == 0 {
		q.cv.Wait()
	}
	return q.popLocked()
}

func (q *ThreadSafeQueueTwoStacks) Close() {
	q.mu.Lock()
	defer q.mu.Unlock()
	q.closed = true
	q.cv.Broadcast()
}

// Empty 返回持锁期间的快照；返回后队列可能被其他 goroutine 修改。
func (q *ThreadSafeQueueTwoStacks) Empty() bool {
	q.mu.Lock()
	defer q.mu.Unlock()
	return len(q.in) == 0 && len(q.out) == 0
}

func check(ok bool, message string) {
	if !ok {
		panic(message)
	}
}

func testSingleThreadFIFOAndClose() {
	q := NewThreadSafeQueueTwoStacks()
	check(q.Empty(), "initial queue must be empty")
	_, ok := q.TryPop()
	check(!ok, "empty TryPop must fail")
	check(q.Push(1) && q.Push(2) && q.Push(3), "push failed")
	value, ok := q.TryPop()
	check(ok && value == 1, "FIFO mismatch")
	check(q.Push(4), "push with nonempty output stack failed")
	q.Close()
	q.Close()
	check(!q.Push(5), "closed queue accepted push")
	for expected := 2; expected <= 4; expected++ {
		value, ok = q.WaitPop()
		check(ok && value == expected, "drain FIFO mismatch")
	}
	_, ok = q.WaitPop()
	check(!ok && q.Empty(), "closed empty queue must stop")
	fmt.Println("[PASS] testSingleThreadFIFOAndClose")
}

func testMultiProducerConsumer() {
	const producers, consumers, perProducer = 4, 4, 10000
	q := NewThreadSafeQueueTwoStacks()
	var producersDone, consumersDone sync.WaitGroup
	// 每个消费者独占一个切片，Wait 后统一检查每个值恰好出现一次。
	consumed := make([][]int, consumers)
	for c := 0; c < consumers; c++ {
		consumersDone.Add(1)
		go func(index int) {
			defer consumersDone.Done()
			for {
				value, ok := q.WaitPop()
				if !ok {
					return
				}
				consumed[index] = append(consumed[index], value)
			}
		}(c)
	}
	for p := 0; p < producers; p++ {
		producersDone.Add(1)
		go func(id int) {
			defer producersDone.Done()
			for k := 1; k <= perProducer; k++ {
				check(q.Push(id*perProducer+k), "producer push failed")
			}
		}(p)
	}
	producersDone.Wait()
	q.Close()
	consumersDone.Wait()
	const expectedCount = producers * perProducer
	seen := make([]bool, expectedCount+1)
	count, sum := 0, int64(0)
	for _, values := range consumed {
		for _, value := range values {
			check(value >= 1 && value <= expectedCount, "value out of range")
			check(!seen[value], "duplicate value")
			seen[value] = true
			count++
			sum += int64(value)
		}
	}
	check(q.Empty() && count == expectedCount, "missing values")
	check(sum == int64(expectedCount)*(expectedCount+1)/2, "sum mismatch")
	fmt.Printf("[PASS] testMultiProducerConsumer (count=%d, sum=%d)\n", count, sum)
}

func main() {
	testSingleThreadFIFOAndClose()
	testMultiProducerConsumer()
	fmt.Println("All tests passed!")
}
