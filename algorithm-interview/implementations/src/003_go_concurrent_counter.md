# Go 并发计数器

## 题目描述

实现一个支持多个 Goroutine 并发访问的计数器，提供递增和读取当前值的操作，避免共享变量的数据竞争。以下分别使用原子操作、互斥锁和 channel 实现；每段代码都是独立的可运行程序。

## 1. sync/atomic：原子操作

适合独立整数的计数和统计。`atomic.Int64` 需要 Go 1.19 或更新版本；原子操作不能自动保证多个变量或多个步骤组成的逻辑整体原子性。

```go
package main

import (
    "fmt"
    "sync"
    "sync/atomic"
)

type AtomicCounter struct {
    val atomic.Int64
}

func (c *AtomicCounter) Inc() { c.val.Add(1) }
func (c *AtomicCounter) Value() int64 { return c.val.Load() }

func main() {
    var counter AtomicCounter
    var wg sync.WaitGroup
    for i := 0; i < 1000; i++ {
        wg.Add(1)
        go func() {
            defer wg.Done()
            counter.Inc()
        }()
    }
    wg.Wait()
    fmt.Println("最终计数:", counter.Value()) // 1000
}
```

## 2. sync.Mutex：互斥锁

互斥锁保护计数值及相关临界区，适合需要维护多个关联字段或执行组合操作的场景。读取和写入都必须遵守相同的加锁规则。

```go
package main

import (
    "fmt"
    "sync"
)

type MutexCounter struct {
    mu  sync.Mutex
    val int
}

func (c *MutexCounter) Inc() {
    c.mu.Lock()
    defer c.mu.Unlock()
    c.val++
}

func (c *MutexCounter) Value() int {
    c.mu.Lock()
    defer c.mu.Unlock()
    return c.val
}

func main() {
    var counter MutexCounter
    var wg sync.WaitGroup
    for i := 0; i < 1000; i++ {
        wg.Add(1)
        go func() {
            defer wg.Done()
            counter.Inc()
        }()
    }
    wg.Wait()
    fmt.Println("最终计数:", counter.Value()) // 1000
}
```

## 3. channel：通过通信管理状态

一个后台 Goroutine 独占计数值，其他 Goroutine 通过 channel 请求递增或读取。该模式适合串行处理事件，或结合 `select` 协调其他事件。

```go
package main

import (
    "fmt"
    "sync"
)

type ChanCounter struct {
    incCh chan struct{}
    getCh chan chan int
    done  chan struct{}
}

func NewChanCounter() *ChanCounter {
    c := &ChanCounter{
        incCh: make(chan struct{}),
        getCh: make(chan chan int),
        done:  make(chan struct{}),
    }
    go func() {
        val := 0
        for {
            select {
            case <-c.incCh:
                val++
            case replyCh := <-c.getCh:
                replyCh <- val
            case <-c.done:
                return
            }
        }
    }()
    return c
}

func (c *ChanCounter) Inc() { c.incCh <- struct{}{} }

func (c *ChanCounter) Value() int {
    replyCh := make(chan int)
    c.getCh <- replyCh
    return <-replyCh
}

// Close 只能调用一次，且必须在所有 Inc 和 Value 调用结束后调用。
func (c *ChanCounter) Close() { close(c.done) }

func main() {
    counter := NewChanCounter()
    var wg sync.WaitGroup
    for i := 0; i < 1000; i++ {
        wg.Add(1)
        go func() {
            defer wg.Done()
            counter.Inc()
        }()
    }
    wg.Wait()
    fmt.Println("最终计数:", counter.Value()) // 1000
    counter.Close()
}
```

### replyCh 的作用

`getCh` 的类型是 `chan chan int`：调用方通过它发送读取请求，并附上一个用于接收结果的 `replyCh`。后台 Goroutine 收到该通道后，将当前计数发送给对应的调用方。每次调用 `Value` 都创建独立的回执通道，使并发请求和响应能够明确配对；使用共享响应通道时则需要额外的协调机制。

示例的 `Close` 用于结束后台 Goroutine。调用方必须先等待所有计数和读取操作结束，再调用一次 `Close`；关闭后不能再调用 `Inc` 或 `Value`。

## 选型与排查

| 方案 | 适用场景 | 特点 |
| --- | --- | --- |
| `sync/atomic` | 独立整数计数、指标统计 | 接口简单；不能直接保护复合状态 |
| `sync.Mutex` | 计数及关联状态、组合逻辑 | 临界区语义清晰；竞争激烈时可能阻塞 |
| channel | 事件驱动、串行化状态操作 | 状态由单个 Goroutine 管理；需要管理其生命周期 |

具体性能取决于负载和竞争情况，应通过基准测试比较，不应一概断言某种方案总是最快。

并发读写普通变量时，`val++` 不是原子操作，可能丢失更新并产生数据竞争。开发时可使用 `go run -race 文件名.go` 或 `go test -race ./...` 检测运行过程中发生的数据竞争。
