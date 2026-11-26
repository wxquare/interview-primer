# 题目：实现 Go 协程池

设计并实现一个处理批量任务的协程池，要求：

1. 启动固定数量的 worker Goroutine，并通过有界任务队列分发任务。
2. 使用 `context.Context` 支持取消；任务应主动响应 context。
3. 取消后停止调度，并等待已开始的任务结束，避免遗留 worker。
4. 捕获任务中的 panic，将其转为该任务的错误，避免单个任务导致整个程序退出。
5. 按输入顺序返回各任务的结果，并标识未开始的任务。

## 参考实现

[concurrency_worker_pool.go](concurrency_worker_pool.go) 中的 `RunPool` 展示了固定 worker、有界队列、取消处理和任务收尾。

```go
func RunPool(ctx context.Context, workers, queueCapacity int, tasks []Job) ([]error, error)
```

其中 `workers` 指定并发 worker 数，`queueCapacity` 指定等待队列容量；返回的错误切片与输入任务一一对应。已开始的任务必须配合 context 取消，否则等待它结束的时间无法保证。
