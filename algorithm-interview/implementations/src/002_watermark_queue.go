// 题目：实现高低水位控制的生产者消费者队列
//
// 设计一个线程安全的先进先出队列，支持多个生产者和消费者并发操作：
//   - 当队列长度超过高水位 100 时，暂停生产；直到队列长度降至低水位 20 或以下，才恢复生产。
//   - 队列为空时，消费者等待生产者添加元素。
//   - 所有生产者完成后，消费者继续取出剩余元素；队列清空后退出。
//
// 示例启动 200 个生产者和 200 个消费者，每个生产者生产 2 个元素。

package main

import (
	"fmt"
	"sync"
	"time"
)

const (
	highWater    = 100 // 队列长度 > 100 时触发停产
	lowWater     = 20  // 队列长度 <= 20 时恢复生产
	numProducers = 200
	numConsumers = 200
	itemsPerProd = 2 // 每个生产者生产 2 个，共 400 个；消费者共消费 400 个
)

type WatermarkQueue struct {
	mu            sync.Mutex
	notFull       *sync.Cond
	notEmpty      *sync.Cond
	queue         []int
	paused        bool
	producersDone bool
}

func NewWatermarkQueue() *WatermarkQueue {
	q := &WatermarkQueue{
		queue: make([]int, 0, highWater+1),
	}
	q.notFull = sync.NewCond(&q.mu)
	q.notEmpty = sync.NewCond(&q.mu)
	return q
}

func (q *WatermarkQueue) Produce(prodID, val int) {
	q.mu.Lock()

	// 若当前已处于暂停态，或队列已超上限，则进入高水位暂停并等待
	if len(q.queue) > highWater {
		q.paused = true
	}
	for q.paused || len(q.queue) > highWater {
		q.notFull.Wait()
	}

	q.queue = append(q.queue, val)
	if len(q.queue) > highWater {
		q.paused = true
	}
	curSize := len(q.queue)
	q.mu.Unlock()

	fmt.Printf("[Producer %d] pushed %d | queue size: %d\n", prodID, val, curSize)
	q.notEmpty.Signal()
}

func (q *WatermarkQueue) Consume(consID int) (int, bool) {
	q.mu.Lock()

	for len(q.queue) == 0 && !q.producersDone {
		q.notEmpty.Wait()
	}

	if len(q.queue) == 0 && q.producersDone {
		q.mu.Unlock()
		return 0, false
	}

	val := q.queue[0]
	q.queue = q.queue[1:]
	curSize := len(q.queue)

	// 队列回落到低水位及以下时，解除停产状态并唤醒所有等待的生产者
	shouldWakeProducers := false
	if q.paused && curSize <= lowWater {
		q.paused = false
		shouldWakeProducers = true
	}
	q.mu.Unlock()

	if shouldWakeProducers {
		q.notFull.Broadcast()
	}

	fmt.Printf("  [Consumer %d] popped %d | queue size: %d\n", consID, val, curSize)
	return val, true
}

func (q *WatermarkQueue) MarkProducersDone() {
	q.mu.Lock()
	q.producersDone = true
	q.mu.Unlock()
	q.notEmpty.Broadcast()
}

func main() {
	wq := NewWatermarkQueue()

	var prodWG sync.WaitGroup
	for i := 0; i < numProducers; i++ {
		prodWG.Add(1)
		go func(id int) {
			defer prodWG.Done()
			for k := 0; k < itemsPerProd; k++ {
				wq.Produce(id, id*100+k)
			}
		}(i)
	}

	var consWG sync.WaitGroup
	for i := 0; i < numConsumers; i++ {
		consWG.Add(1)
		go func(id int) {
			defer consWG.Done()
			for k := 0; k < itemsPerProd; k++ {
				// 稍微模拟一点消费耗时，更容易观察到高低水位波动
				time.Sleep(time.Millisecond)
				if _, ok := wq.Consume(id); !ok {
					return
				}
			}
		}(i)
	}

	prodWG.Wait()
	wq.MarkProducersDone()
	consWG.Wait()

	fmt.Println("=== All producers and consumers finished ===")
}
