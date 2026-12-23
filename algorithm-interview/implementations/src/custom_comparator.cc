// C++17 自定义比较：sort、priority_queue 和 set。
// 比较器必须满足严格弱序：comp(x, x) 为 false，不能用 <= 或 >=。
// 自定义规则优先使用 lambda；sort 的 comp(a, b) 为 true 表示 a 排在 b 前面。
// priority_queue：comp(a, b) 为 true，表示 a 的优先级低于 b；top 是最高优先级。
// 编译：g++ -std=c++17 algorithm-interview/implementations/src/custom_comparator.cc -o
// .agents/build/comparator
#include <algorithm>
#include <cassert>
#include <functional>
#include <iostream>
#include <queue>
#include <set>
#include <string>
#include <utility>
#include <vector>

using namespace std;

struct Node {
    int score;
    int id;
    string name;

    // 默认比较：先按 score 升序，再按 id 升序。
    bool operator<(const Node &other) const {
        if (score != other.score)
            return score < other.score;
        return id < other.id;
    }
};

// 普通函数：sort 可以直接传入函数名。
bool compareNode(const Node &a, const Node &b) {
    if (a.score != b.score)
        return a.score > b.score; // 分数高的排前面
    return a.id < b.id;           // 分数相同，id 小的排前面
}

// 函数对象：sort 和 priority_queue 都可以使用。
struct LowerPriority {
    bool operator()(const Node &a, const Node &b) const {
        if (a.score != b.score)
            return a.score < b.score; // 分数低，优先级低
        return a.id > b.id;           // 分数相同，id 大的优先级低
    }
};

void demonstrateSort() {
    vector<int> nums = {3, 1, 2};
    sort(nums.begin(), nums.end()); // less<int>：升序
    assert((nums == vector<int>{1, 2, 3}));
    sort(nums.begin(), nums.end(), greater<int>()); // 降序
    assert((nums == vector<int>{3, 2, 1}));

    // pair、vector 默认按字典序比较。
    vector<pair<int, int>> pairs = {{2, 1}, {1, 3}, {1, 2}};
    sort(pairs.begin(), pairs.end());
    assert((pairs == vector<pair<int, int>>{{1, 2}, {1, 3}, {2, 1}}));
    vector<vector<int>> vectors = {{1, 3, 2}, {1, 2, 3}};
    sort(vectors.begin(), vectors.end());
    assert((vectors.front() == vector<int>{1, 2, 3}));

    vector<Node> nodes = {{80, 2, "B"}, {90, 3, "C"}, {90, 1, "A"}};
    sort(nodes.begin(), nodes.end()); // 使用 Node::operator<
    assert(nodes.front().score == 80);
    // 首选 lambda：分数降序、id 升序。
    sort(nodes.begin(), nodes.end(), [](const Node &a, const Node &b) {
        if (a.score != b.score)
            return a.score > b.score;
        return a.id < b.id;
    });
    assert(nodes[0].id == 1 && nodes[1].id == 3 && nodes[2].id == 2);
    sort(nodes.begin(), nodes.end(), compareNode); // 对照：普通函数
    assert(nodes.front().id == 1);
}

void demonstratePriorityQueue() {
    priority_queue<int> maxHeap; // 默认 less<int>，最大值在顶端
    priority_queue<int, vector<int>, greater<int>> minHeap;
    for (int value : {3, 1, 2}) {
        maxHeap.push(value);
        minHeap.push(value);
    }
    assert(maxHeap.top() == 3 && minHeap.top() == 1);

    // pair 默认按字典序；greater 则得到字典序最小堆。
    priority_queue<pair<int, int>> maxPair;
    priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> minPair;
    for (auto value : {pair<int, int>{2, 1}, {1, 3}, {1, 2}}) {
        maxPair.push(value);
        minPair.push(value);
    }
    assert((maxPair.top() == pair<int, int>{2, 1}));
    assert((minPair.top() == pair<int, int>{1, 2}));

    priority_queue<Node> defaultHeap; // 使用 operator<：最大 score、最大 id 在顶端
    defaultHeap.push({90, 1, "A"});
    defaultHeap.push({90, 3, "C"});
    assert(defaultHeap.top().id == 3);

    // 首选 lambda：C++17 用 decltype 指定类型，并传入比较器对象。
    auto lowerPriority = [](const Node &a, const Node &b) {
        if (a.score != b.score)
            return a.score < b.score;
        return a.id > b.id;
    };
    priority_queue<Node, vector<Node>, decltype(lowerPriority)> heap(lowerPriority);
    heap.push({80, 2, "B"});
    heap.push({90, 3, "C"});
    heap.push({90, 1, "A"});
    assert(heap.top().id == 1);
    heap.pop();
    assert(heap.top().id == 3);

    // 对照：也可以使用函数对象。
    priority_queue<Node, vector<Node>, LowerPriority> objectHeap;
    objectHeap.push({80, 2, "B"});
    objectHeap.push({90, 1, "A"});
    assert(objectHeap.top().id == 1);
}

void demonstrateSet() {
    set<int, greater<int>> descending = {1, 3, 2};
    assert(*descending.begin() == 3);

    // set 按比较器判断等价：双方互不小于对方时视为同一键。
    set<Node> nodes;
    nodes.insert({90, 1, "A"});
    nodes.insert({90, 2, "B"});        // score 相同，id 不同，两个节点都保留
    nodes.insert({90, 1, "另一名称"}); // score、id 相同，name 不参与比较
    assert(nodes.size() == 2);
}

int main() {
    demonstrateSort();
    demonstratePriorityQueue();
    demonstrateSet();
    cout << "排序、优先队列和 set 的比较器示例通过。\n";
    return 0;
}
