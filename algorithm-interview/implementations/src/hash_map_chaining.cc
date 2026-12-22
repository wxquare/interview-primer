// 题目：实现 HashMap。练习约定：int 键值，拉链法，负载因子阈值 0.75。
// 平均查询/插入/删除 O(1)，最坏 O(n)，扩容 O(n)，空间 O(n+桶数)。
// 运行：g++ -std=c++17 hash_map_chaining.cc -o map && ./map
#include <functional>
#include <iostream>
#include <list>
#include <optional>
#include <stdexcept>
#include <utility>
#include <vector>

using namespace std;
class HashMap {
    using Bucket = list<pair<int, int>>;
    vector<Bucket> buckets;
    size_t itemCount = 0;
    size_t bucket(int key) const {
        return hash<int>{}(key) % buckets.size();
    }
    void rehash(size_t capacity) {
        vector<Bucket> fresh(capacity);
        for (const auto &entries : buckets)
            for (const auto &entry : entries)
                fresh[hash<int>{}(entry.first) % capacity].push_back(entry);
        buckets.swap(fresh);
    }

  public:
    explicit HashMap(size_t capacity = 8) : buckets(capacity) {
        if (!capacity)
            throw invalid_argument("zero bucket count");
    }
    void put(int key, int value) {
        for (auto &entry : buckets[bucket(key)])
            if (entry.first == key) {
                entry.second = value;
                return;
            }
        if (static_cast<double>(itemCount + 1) / buckets.size() > 0.75)
            rehash(buckets.size() * 2);
        buckets[bucket(key)].emplace_back(key, value);
        ++itemCount;
    }
    optional<int> get(int key) const {
        for (const auto &entry : buckets[bucket(key)])
            if (entry.first == key)
                return entry.second;
        return nullopt;
    }
    bool erase(int key) {
        auto &entries = buckets[bucket(key)];
        for (auto it = entries.begin(); it != entries.end(); ++it)
            if (it->first == key) {
                entries.erase(it);
                --itemCount;
                return true;
            }
        return false;
    }
    size_t size() const {
        return itemCount;
    }
};
int main() {
    HashMap map;
    map.put(-1, 5);
    map.put(7, 9);
    map.put(-1, 6);
    cout << map.get(-1).value_or(0) << '\n';
    map.erase(7);
}
