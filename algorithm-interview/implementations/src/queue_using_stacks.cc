// 题目：两个栈实现队列；仅当输出栈为空时转移输入栈。
// 入队 O(1)，出队/取首摊还 O(1)、最坏 O(n)，空间 O(n)，空队列抛异常。
// 运行：g++ -std=c++17 queue_using_stacks.cc -o queue && ./queue
#include <iostream>
#include <stack>
#include <stdexcept>

using namespace std;
class StackQueue {
    stack<int> input, output;
    void prepare() {
        if (output.empty())
            while (!input.empty()) {
                output.push(input.top());
                input.pop();
            }
    }

  public:
    void push(int value) {
        input.push(value);
    }
    int front() {
        prepare();
        if (output.empty())
            throw out_of_range("empty queue");
        return output.top();
    }
    int pop() {
        int value = front();
        output.pop();
        return value;
    }
    bool empty() const {
        return input.empty() && output.empty();
    }
};
int main() {
    StackQueue queue;
    queue.push(1);
    queue.push(2);
    cout << queue.pop() << '\n';
}
