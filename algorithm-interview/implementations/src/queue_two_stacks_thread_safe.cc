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

template <typename T> class ThreadSafeQueueTwoStacks {
  private:
    std::stack<T> in;
    std::stack<T> out;
    mutable std::mutex mtx;
    std::condition_variable cv;
    bool closed;

    // 调用方必须已持有 mtx
    void move_locked() {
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
            std::lock_guard<std::mutex> lock(mtx);
            if (closed)
                return false;
            in.push(std::move(value));
        }
        cv.notify_one();
        return true;
    }

    // 非阻塞尝试弹出：true 表示成功，false 表示队列为空
    bool try_pop(T &out_val) {
        std::lock_guard<std::mutex> lock(mtx);
        move_locked();
        if (out.empty())
            return false;
        out_val = std::move(out.top());
        out.pop();
        return true;
    }

    // 阻塞弹出：false 表示队列已关闭且已清空
    bool wait_pop(T &out_val) {
        std::unique_lock<std::mutex> lock(mtx);
        cv.wait(lock, [this] { return closed || !in.empty() || !out.empty(); });
        move_locked();
        if (out.empty())
            return false;
        out_val = std::move(out.top());
        out.pop();
        return true;
    }

    void close() {
        {
            std::lock_guard<std::mutex> lock(mtx);
            closed = true;
        }
        cv.notify_all();
    }

    bool empty() const {
        std::lock_guard<std::mutex> lock(mtx);
        return in.empty() && out.empty();
    }
};

// 测试 1：单线程 FIFO 顺序、空队列 try_pop、close 后拒绝 push
void test_single_thread_fifo_and_close() {
    ThreadSafeQueueTwoStacks<int> q;
    int val = 0;

    assert(q.empty());
    assert(!q.try_pop(val));
    assert(q.push(1));
    assert(q.push(2));
    assert(q.push(3));
    assert(!q.empty());

    assert(q.try_pop(val) && val == 1);
    assert(q.push(4)); // out 非空时再 push，验证惰性搬运
    assert(q.try_pop(val) && val == 2);
    assert(q.try_pop(val) && val == 3);
    assert(q.try_pop(val) && val == 4);
    assert(!q.try_pop(val));
    assert(q.empty());

    q.close();
    assert(!q.push(5));
    assert(!q.wait_pop(val));
    std::cout << "[PASS] test_single_thread_fifo_and_close\n";
}

// 测试 2：多生产者、多消费者并发，校验消费总数与求和
void test_multi_producer_consumer() {
    const int num_producers = 4;
    const int items_per_producer = 10000;
    const int num_consumers = 4;

    ThreadSafeQueueTwoStacks<long long> q;
    std::vector<std::thread> producers;
    std::vector<std::thread> consumers;
    std::vector<long long> consumed_sums(num_consumers, 0);
    std::vector<int> consumed_counts(num_consumers, 0);

    for (int i = 0; i < num_consumers; ++i) {
        consumers.emplace_back([&, i] {
            long long val = 0;
            while (q.wait_pop(val)) {
                consumed_sums[i] += val;
                consumed_counts[i] += 1;
            }
        });
    }
    for (int p = 0; p < num_producers; ++p) {
        producers.emplace_back([&, p] {
            for (int k = 1; k <= items_per_producer; ++k) {
                long long item = static_cast<long long>(p) * items_per_producer + k;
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

    long long total_count = 0;
    long long total_sum = 0;
    for (int i = 0; i < num_consumers; ++i) {
        total_count += consumed_counts[i];
        total_sum += consumed_sums[i];
    }
    long long expected_count = static_cast<long long>(num_producers) * items_per_producer;
    long long expected_sum = expected_count * (expected_count + 1) / 2;
    assert(q.empty());
    assert(total_count == expected_count);
    assert(total_sum == expected_sum);
    std::cout << "[PASS] test_multi_producer_consumer (count=" << total_count
              << ", sum=" << total_sum << ")\n";
}

int main() {
    test_single_thread_fifo_and_close();
    test_multi_producer_consumer();
    std::cout << "All tests passed!\n";
    return 0;
}
