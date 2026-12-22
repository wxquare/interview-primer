// 题目：三个线程形成死锁。每个线程先持有一把锁，同步后等待下一把，形成等待环。
// 默认只说明用法；显式 --deadlock 会永久阻塞，需要手动终止进程。
// 时间：死锁后不终止；空间 O(1)。
// 运行：g++ -std=c++17 -pthread concurrency_three_thread_deadlock.cc -o deadlock
//       ./deadlock --deadlock
#include <array>
#include <condition_variable>
#include <iostream>
#include <mutex>
#include <string>
#include <thread>

using namespace std;
int main(int argc, char **argv) {
    if (argc != 2 || string(argv[1]) != "--deadlock") {
        cout << "Run with --deadlock to create the intentional circular wait.\n";
        return 0;
    }
    array<mutex, 3> resources;
    mutex barrierMutex;
    condition_variable barrier;
    int acquired = 0;
    auto work = [&](int i) {
        lock_guard<mutex> first(resources[i]);
        {
            unique_lock<mutex> lock(barrierMutex);
            ++acquired;
            barrier.notify_all();
            barrier.wait(lock, [&] { return acquired == 3; });
        }
        lock_guard<mutex> second(resources[(i + 1) % 3]);
    };
    thread a(work, 0), b(work, 1), c(work, 2);
    a.join();
    b.join();
    c.join();
}
