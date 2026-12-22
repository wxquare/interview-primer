// 题目：单向链表。练习约定：int 节点，独占所有权，不支持复制。
// 头尾插入 O(1)，删除指定值/反转 O(n)，空间 O(n)。
// 运行：g++ -std=c++17 linked_list.cc -o list && ./list
#include <iostream>
#include <memory>
#include <utility>

using namespace std;
class LinkedList {
    struct Node {
        int value;
        unique_ptr<Node> next;
        explicit Node(int v) : value(v) {}
    };
    unique_ptr<Node> head;
    Node *tail = nullptr;
    size_t itemCount = 0;

  public:
    LinkedList() = default;
    LinkedList(const LinkedList &) = delete;
    LinkedList &operator=(const LinkedList &) = delete;
    ~LinkedList() {
        clear();
    }
    void push_front(int value) {
        auto node = make_unique<Node>(value);
        if (!head)
            tail = node.get();
        node->next = std::move(head);
        head = std::move(node);
        ++itemCount;
    }
    void push_back(int value) {
        auto node = make_unique<Node>(value);
        Node *raw = node.get();
        if (tail)
            tail->next = std::move(node);
        else
            head = std::move(node);
        tail = raw;
        ++itemCount;
    }
    bool eraseFirst(int value) {
        auto *link = &head;
        Node *previous = nullptr;
        while (*link && (*link)->value != value) {
            previous = link->get();
            link = &((*link)->next);
        }
        if (!*link)
            return false;
        auto removed = std::move(*link);
        *link = std::move(removed->next);
        if (!*link)
            tail = previous;
        --itemCount;
        return true;
    }
    void reverse() {
        tail = head.get();
        unique_ptr<Node> previous;
        while (head) {
            auto next = std::move(head->next);
            head->next = std::move(previous);
            previous = std::move(head);
            head = std::move(next);
        }
        head = std::move(previous);
    }
    void clear() {
        // 迭代释放，避免超长链表递归析构耗尽调用栈。
        while (head) {
            auto node = std::move(head);
            head = std::move(node->next);
        }
        tail = nullptr;
        itemCount = 0;
    }
    size_t size() const {
        return itemCount;
    }
    void print() const {
        for (auto *p = head.get(); p; p = p->next.get())
            cout << p->value << ' ';
        cout << '\n';
    }
};
int main() {
    LinkedList list;
    list.push_back(1);
    list.push_back(2);
    list.push_front(0);
    list.eraseFirst(1);
    list.reverse();
    list.print();
}
