/* Hello World program */

#include <iostream>

#include <condition_variable>
#include <functional>
#include <mutex>
#include <queue>
#include <thread>

using namespace std;

// 几个要求
// 1、多线程生产者、多线程消费者
// 2、当队列超过>100时，生产者停止生产，队列<20，消费者停止消费
// 3、适当加一些print来验证你的程序，不然整个程序跑起来，你是不知道程序是什么情况的

queue<int> q;
mutex m;
condition_variable cv1; // for 100;
condition_variable cv2; // for 20;

void produce(int x) {
    unique_lock<mutex> lck(m);

    // cycle check.
    while (q.size() > 100) {
        cv1.wait(lck);
    }
    q.push(x);
    cout << "produce:" << x << endl;
    if (q.size() >= 20)
        cv2.notify_all();
}

void consume() {
    unique_lock<mutex> lck(m);
    while (q.size() < 20)
        cv2.wait(lck);

    cout << "consume:" << q.front() << endl;
    q.pop();
    if (q.size() < 100)
        cv1.notify_all();
}

int main() {
    thread producers[200];
    for (int i = 0; i < 200; i++) {
        producers[i] = thread(produce, i);
    }

    thread consumers[200];
    for (int i = 0; i < 200; i++) {
        consumers[i] = thread(consume);
    }

    for (auto &p : producers) {
        p.join();
    }
    for (auto &c : consumers) {
        c.join();
    }

    // std::cout << "Hello World!";
    return 0;
}