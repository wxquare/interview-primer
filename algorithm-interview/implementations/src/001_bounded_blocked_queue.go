// 题目：实现有界阻塞队列
//
// 设计一个线程安全的先进先出队列，初始化时指定容量。实现以下操作：
//   - Enqueue：将元素加入队尾；队列已满时阻塞，直到有空位。
//   - Dequeue：移除并返回队首元素；队列为空时阻塞，直到有元素。
//   - Size：返回队列当前的元素数量。
//
// 队列需要支持多个生产者和消费者并发访问，且元素数量不得超过指定容量。

package main

import (
	"fmt"
	"sync"
	"time"
)

type BoundedBlockingQueue struct {
	capacity int
	queue    []int
	mu       sync.Mutex
	notFull  *sync.Cond
	notEmpty *sync.Cond
}

func NewBoundedBlockingQueue(capacity int) *BoundedBlockingQueue {
	q := &BoundedBlockingQueue{
		capacity: capacity,
		queue:    make([]int, 0, capacity),
	}
	q.notFull = sync.NewCond(&q.mu)
	q.notEmpty = sync.NewCond(&q.mu)
	return q
}

func (q *BoundedBlockingQueue) Enqueue(element int) {
	q.mu.Lock()
	defer q.mu.Unlock()

	for len(q.queue) == q.capacity {
		q.notFull.Wait()
	}

	q.queue = append(q.queue, element)
	// 唤醒等待非空的消费者（用 Broadcast 避免多协程场景下的潜在漏唤醒）
	q.notEmpty.Broadcast()
}

func (q *BoundedBlockingQueue) Dequeue() int {
	q.mu.Lock()
	defer q.mu.Unlock()

	for len(q.queue) == 0 {
		q.notEmpty.Wait()
	}

	val := q.queue[0]
	q.queue = q.queue[1:]
	// 唤醒等待非满的生产者
	q.notFull.Broadcast()
	return val
}

func (q *BoundedBlockingQueue) Size() int {
	q.mu.Lock()
	defer q.mu.Unlock()
	return len(q.queue)
}

func main() {
	const capacity = 5
	const numProducers = 4
	const numConsumers = 4
	const itemsPerProducer = 10

	q := NewBoundedBlockingQueue(capacity)

	var prodWG sync.WaitGroup
	var consWG sync.WaitGroup

	// 启动生产者
	for p := 0; p < numProducers; p++ {
		prodWG.Add(1)
		go func(pid int) {
			defer prodWG.Done()
			for i := 0; i < itemsPerProducer; i++ {
				val := pid*100 + i
				q.Enqueue(val)
				fmt.Printf("[Producer %d] Enqueue %d | approx size: %d\n", pid, val, q.Size())
				time.Sleep(5 * time.Millisecond)
			}
		}(p)
	}

	// 启动消费者（消费略慢，更容易触发队列打满阻塞）
	for c := 0; c < numConsumers; c++ {
		consWG.Add(1)
		go func(cid int) {
			defer consWG.Done()
			for i := 0; i < itemsPerProducer; i++ {
				time.Sleep(12 * time.Millisecond)
				val := q.Dequeue()
				fmt.Printf("  [Consumer %d] Dequeue %d | approx size: %d\n", cid, val, q.Size())
			}
		}(c)
	}

	prodWG.Wait()
	consWG.Wait()

	fmt.Printf("Done! Final queue size: %d\n", q.Size())
}
