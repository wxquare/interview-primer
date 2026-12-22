// 题目：实现栈。int 动态数组；push 摊还 O(1)，pop/top O(1)，空间 O(容量)。
// 练习约定：空栈访问抛异常。运行：g++ -std=c++17 stack_array.cc -o stack && ./stack
#include <algorithm>
#include <iostream>
#include <memory>
#include <stdexcept>

using namespace std;
class ArrayStack {
    unique_ptr<int[]> data = make_unique<int[]>(4);
    size_t itemCount = 0, capacity = 4;

  public:
    void push(int value) {
        if (itemCount == capacity) {
            auto fresh = make_unique<int[]>(capacity * 2);
            copy_n(data.get(), itemCount, fresh.get());
            data.swap(fresh);
            capacity *= 2;
        }
        data[itemCount++] = value;
    }
    int top() const {
        if (empty())
            throw out_of_range("empty stack");
        return data[itemCount - 1];
    }
    int pop() {
        int value = top();
        --itemCount;
        return value;
    }
    bool empty() const {
        return itemCount == 0;
    }
    size_t size() const {
        return itemCount;
    }
};
int main() {
    ArrayStack stack;
    stack.push(1);
    stack.push(2);
    cout << stack.pop() << '\n';
}
