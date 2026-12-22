// 题目：两个栈实现线程安全队列，支持非阻塞/阻塞出队与关闭。
// mutex 保护两个栈及整次转移；push O(1)，pop 摊还 O(1)、最坏 O(n)，空间 O(n)。
// close 后拒绝 push，已有元素仍可取出；销毁队列前必须结束所有访问线程。
// 运行（仓库根目录）：
// g++ -std=c++17 -pthread algorithm-interview/implementations/src/queue_two_stacks_thread_safe.cc
// -o .agents/build/queue .agents/build/queue
#include <cassert>
#include <condition_variable>
#include <iostream>
#include <mutex>
#include <stack>
#include <thread>
#include <utility>
#include <vector>

using namespace std;

template <typename T> class ThreadSafeQueueTwoStacks {
  private:
    stack<T> in;
    stack<T> out;
    mutable mutex mtx;
    condition_variable cv;
    bool closed;

    // 调用方必须已持有 mtx
    void moveLocked() {
        if (!out.empty())
            return;
        while (!in.empty()) {
            out.push(std::move(in.top()));
            in.pop();
        }
    }

  public:
    ThreadSafeQueueTwoStacks() : closed(false) {}

    bool push(T value) {
        {
            lock_guard<mutex> lock(mtx);
            if (closed)
                return false;
            in.push(std::move(value));
        }
        cv.notify_one();
        return true;
    }

    // 非阻塞尝试弹出：true 表示成功，false 表示队列为空
    bool tryPop(T &outVal) {
        lock_guard<mutex> lock(mtx);
        moveLocked();
        if (out.empty())
            return false;
        outVal = std::move(out.top());
        out.pop();
        return true;
    }

    // 阻塞弹出：false 表示队列已关闭且已清空
    bool waitPop(T &outVal) {
        unique_lock<mutex> lock(mtx);
        cv.wait(lock, [this] { return closed || !in.empty() || !out.empty(); });
        moveLocked();
        if (out.empty())
            return false;
        outVal = std::move(out.top());
        out.pop();
        return true;
    }

    void close() {
        {
            lock_guard<mutex> lock(mtx);
            closed = true;
        }
        cv.notify_all();
    }

    bool empty() const {
        lock_guard<mutex> lock(mtx);
        return in.empty() && out.empty();
    }
};

// 测试 1：单线程 FIFO 顺序、空队列 try_pop、close 后拒绝 push
void testSingleThreadFifoAndClose() {
    ThreadSafeQueueTwoStacks<int> q;
    int val = 0;

    assert(q.empty());
    assert(!q.tryPop(val));
    assert(q.push(1));
    assert(q.push(2));
    assert(q.push(3));
    assert(!q.empty());

    assert(q.tryPop(val) && val == 1);
    assert(q.push(4)); // out 非空时再 push，验证惰性搬运
    assert(q.tryPop(val) && val == 2);
    assert(q.tryPop(val) && val == 3);
    assert(q.tryPop(val) && val == 4);
    assert(!q.tryPop(val));
    assert(q.empty());

    q.close();
    assert(!q.push(5));
    assert(!q.waitPop(val));
    cout << "[PASS] test_single_thread_fifo_and_close\n";
}

// 测试 2：多生产者、多消费者并发，校验消费总数与求和
void testMultiProducerConsumer() {
    const int numProducers = 4;
    const int itemsPerProducer = 10000;
    const int numConsumers = 4;

    ThreadSafeQueueTwoStacks<long long> q;
    vector<thread> producers;
    vector<thread> consumers;
    vector<long long> consumedSums(numConsumers, 0);
    vector<int> consumedCounts(numConsumers, 0);

    for (int i = 0; i < numConsumers; ++i) {
        consumers.emplace_back([&, i] {
            long long val = 0;
            while (q.waitPop(val)) {
                consumedSums[i] += val;
                consumedCounts[i] += 1;
            }
        });
    }
    for (int p = 0; p < numProducers; ++p) {
        producers.emplace_back([&, p] {
            for (int k = 1; k <= itemsPerProducer; ++k) {
                long long item = static_cast<long long>(p) * itemsPerProducer + k;
                bool ok = q.push(item);
                assert(ok);
            }
        });
    }
    for (auto &t : producers) {
        t.join();
    }
    q.close(); // 生产结束后关闭，消费者处理完剩余数据再退出
    for (auto &t : consumers) {
        t.join();
    }

    long long totalCount = 0;
    long long totalSum = 0;
    for (int i = 0; i < numConsumers; ++i) {
        totalCount += consumedCounts[i];
        totalSum += consumedSums[i];
    }
    long long expectedCount = static_cast<long long>(numProducers) * itemsPerProducer;
    long long expectedSum = expectedCount * (expectedCount + 1) / 2;
    assert(q.empty());
    assert(totalCount == expectedCount);
    assert(totalSum == expectedSum);
    cout << "[PASS] test_multi_producer_consumer (count=" << totalCount << ", sum=" << totalSum
         << ")\n";
}

int main() {
    testSingleThreadFifoAndClose();
    testMultiProducerConsumer();
    cout << "All tests passed!\n";
    return 0;
}
