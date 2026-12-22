// 题目：两个线程交替打印 1–10。条件变量等待谓词，避免虚假唤醒/丢失通知。
// 时间 O(n)，共享状态空间 O(1)。
// 运行：g++ -std=c++17 -pthread concurrency_alternate_numbers.cc -o print && ./print
#include <condition_variable>
#include <iostream>
#include <mutex>
#include <thread>

using namespace std;
int main() {
    mutex mu;
    condition_variable ready;
    int next = 1;
    auto print = [&](int parity) {
        for (;;) {
            unique_lock<mutex> lock(mu);
            ready.wait(lock, [&] { return next > 10 || next % 2 == parity; });
            if (next > 10)
                return;
            cout << next++ << '\n';
            lock.unlock();
            ready.notify_all();
        }
    };
    thread odd(print, 1), even(print, 0);
    odd.join();
    even.join();
}
