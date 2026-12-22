// 题目：使用队列实现栈；单队列插入后旋转，新元素位于队首。
// push O(n)，pop/top O(1)，空间 O(n)。空栈抛异常。
// 运行：g++ -std=c++17 stack_using_queues.cc -o stack && ./stack
#include <iostream>
#include <queue>
#include <stdexcept>

using namespace std;
class QueueStack {
    queue<int> queue;

  public:
    void push(int value) {
        queue.push(value);
        for (size_t i = 1, n = queue.size(); i < n; ++i) {
            queue.push(queue.front());
            queue.pop();
        }
    }
    int top() const {
        if (empty())
            throw out_of_range("empty stack");
        return queue.front();
    }
    int pop() {
        int value = top();
        queue.pop();
        return value;
    }
    bool empty() const {
        return queue.empty();
    }
};
int main() {
    QueueStack stack;
    stack.push(1);
    stack.push(2);
    cout << stack.pop() << '\n';
}
