// LRU 递进学习（C++17）：
// 1. LRUCache：int 键值，哈希表 + 双向链表，get/put 平均 O(1)。
// 2. LRUCacheTTL：增加秒级 TTL，get 不续期，put 重置 TTL。
// 3. GenericLRUCacheTTL<Key, Value>：将 TTL 版泛型化，optional 表示未命中。
// 4. ThreadSafeLRU：基础 LRU 的并发变体，一把锁保护完整操作。
// 5. ThreadSafeLRUCacheTTL<Key, Value>：组合泛型、TTL 和线程安全。
// TTL 为正整数秒，到期时间是 Unix 秒级时间戳，受系统时间调整影响。
// TTL 版先清全部过期项再淘汰：get 平均 O(1)，put O(capacity)。
// 所有版本空间 O(capacity)；加锁版本复杂度不含等待锁的时间。
// 前三个版本不提供线程安全；不要复制缓存（索引保存链表迭代器）。
// 运行（仓库根目录，先创建 .agents/build）：
// g++ -std=c++17 -pthread algorithm-interview/implementations/src/cache_lru.cc -o .agents/build/lru
// .agents/build/lru
#include <ctime>
#include <iostream>
#include <iterator>
#include <list>
#include <mutex>
#include <optional>
#include <stdexcept>
#include <string>
#include <thread>
#include <unordered_map>
#include <utility>

using namespace std;

// 统一约定：链表头最久未使用，尾部最近使用。
// 1. 基础 LRU
class LRUCache {
    list<pair<int, int>> cache;
    unordered_map<int, list<pair<int, int>>::iterator> keyTable;
    int cap;

  public:
    explicit LRUCache(int capacity) : cap(capacity) {
        if (capacity < 0)
            throw invalid_argument("negative capacity");
    }
    LRUCache(const LRUCache &) = delete;
    LRUCache &operator=(const LRUCache &) = delete;

    int get(int key) {
        auto it = keyTable.find(key);
        if (it == keyTable.end())
            return -1;
        cache.splice(cache.end(), cache, it->second);
        return it->second->second;
    }

    void put(int key, int value) {
        if (cap == 0)
            return;
        auto it = keyTable.find(key);
        if (it != keyTable.end()) {
            it->second->second = value;
            cache.splice(cache.end(), cache, it->second);
            return;
        }
        if (cache.size() == static_cast<size_t>(cap)) {
            keyTable.erase(cache.front().first);
            cache.pop_front();
        }
        cache.push_back({key, value});
        keyTable[key] = prev(cache.end());
    }

    void print() const {
        for (const auto &[key, value] : cache)
            cout << key << ':' << value << ' ';
        cout << '\n';
    }
};

// 2. TTL 版：节点增加到期时间戳，单位为秒。
class LRUCacheTTL {
    struct Node {
        int key;
        int value;
        long long expiresSeconds;
    };
    list<Node> cache;
    unordered_map<int, list<Node>::iterator> keyTable;
    int cap;

    static long long nowSeconds() {
        return time(nullptr);
    }

    // 过期顺序和 LRU 顺序不同，不能只清理链表头部。
    void removeExpired(long long currentSeconds) {
        for (auto it = cache.begin(); it != cache.end();) {
            if (it->expiresSeconds <= currentSeconds) {
                keyTable.erase(it->key);
                it = cache.erase(it);
            } else {
                ++it;
            }
        }
    }

  public:
    explicit LRUCacheTTL(int capacity) : cap(capacity) {}
    // 哈希表保存链表迭代器，禁止默认复制。
    LRUCacheTTL(const LRUCacheTTL &) = delete;
    LRUCacheTTL &operator=(const LRUCacheTTL &) = delete;

    int get(int key) {
        auto it = keyTable.find(key);
        if (it == keyTable.end()) {
            return -1;
        }
        auto node = it->second;
        if (node->expiresSeconds <= nowSeconds()) {
            cache.erase(node);
            keyTable.erase(it);
            return -1;
        }
        cache.splice(cache.end(), cache, node);
        return node->value;
    }

    void put(int key, int value, int ttlSeconds) {
        if (ttlSeconds <= 0) {
            throw invalid_argument("TTL must be positive");
        }
        if (cap <= 0) {
            return;
        }
        auto currentSeconds = nowSeconds();
        removeExpired(currentSeconds);
        auto it = keyTable.find(key);
        if (it != keyTable.end()) {
            it->second->value = value;
            it->second->expiresSeconds = currentSeconds + ttlSeconds;
            cache.splice(cache.end(), cache, it->second);
            return;
        }
        if (cache.size() == static_cast<size_t>(cap)) {
            keyTable.erase(cache.front().key);
            cache.pop_front();
        }
        cache.push_back({key, value, currentSeconds + ttlSeconds});
        keyTable[key] = prev(cache.end());
    }
};

// 3. 泛型 TTL 版：将 key/value 类型参数化，用 optional 表达未命中。
// Key 需要支持 hash 和相等比较，Value 需要可复制（get 返回副本）。
template <typename Key, typename Value> class GenericLRUCacheTTL {
    struct Node {
        Key key;
        Value value;
        long long expiresSeconds;
    };
    list<Node> cache;
    unordered_map<Key, typename list<Node>::iterator> keyTable;
    int cap;

    static long long nowSeconds() {
        return time(nullptr);
    }

    // 过期顺序和 LRU 顺序不同，不能只清理链表头部。
    void removeExpired(long long currentSeconds) {
        for (auto it = cache.begin(); it != cache.end();) {
            if (it->expiresSeconds <= currentSeconds) {
                keyTable.erase(it->key);
                it = cache.erase(it);
            } else {
                ++it;
            }
        }
    }

  public:
    explicit GenericLRUCacheTTL(int capacity) : cap(capacity) {}
    // 哈希表保存链表迭代器，禁止默认复制。
    GenericLRUCacheTTL(const GenericLRUCacheTTL &) = delete;
    GenericLRUCacheTTL &operator=(const GenericLRUCacheTTL &) = delete;

    optional<Value> get(const Key &key) {
        auto it = keyTable.find(key);
        if (it == keyTable.end()) {
            return nullopt;
        }
        auto node = it->second;
        if (node->expiresSeconds <= nowSeconds()) {
            cache.erase(node);
            keyTable.erase(it);
            return nullopt;
        }
        cache.splice(cache.end(), cache, node);
        return node->value;
    }

    void put(const Key &key, Value value, int ttlSeconds) {
        if (ttlSeconds <= 0) {
            throw invalid_argument("TTL must be positive");
        }
        if (cap <= 0) {
            return;
        }
        auto currentSeconds = nowSeconds();
        removeExpired(currentSeconds);
        auto it = keyTable.find(key);
        if (it != keyTable.end()) {
            it->second->value = value;
            it->second->expiresSeconds = currentSeconds + ttlSeconds;
            cache.splice(cache.end(), cache, it->second);
            return;
        }
        if (cache.size() == static_cast<size_t>(cap)) {
            keyTable.erase(cache.front().key);
            cache.pop_front();
        }
        cache.push_back({key, value, currentSeconds + ttlSeconds});
        keyTable[key] = prev(cache.end());
    }
};

// 4. 基础 LRU 的线程安全变体
class ThreadSafeLRU {
    list<pair<int, int>> cache;
    unordered_map<int, list<pair<int, int>>::iterator> keyTable;
    int cap;
    mutex mu;

  public:
    explicit ThreadSafeLRU(int capacity) : cap(capacity) {
        if (capacity < 0)
            throw invalid_argument("negative capacity");
    }
    ThreadSafeLRU(const ThreadSafeLRU &) = delete;
    ThreadSafeLRU &operator=(const ThreadSafeLRU &) = delete;

    optional<int> get(int key) {
        lock_guard<mutex> lock(mu);
        auto it = keyTable.find(key);
        if (it == keyTable.end())
            return nullopt;
        cache.splice(cache.end(), cache, it->second);
        return it->second->second;
    }

    void put(int key, int value) {
        lock_guard<mutex> lock(mu);
        if (cap == 0)
            return;
        auto it = keyTable.find(key);
        if (it != keyTable.end()) {
            it->second->second = value;
            cache.splice(cache.end(), cache, it->second);
            return;
        }
        if (cache.size() == static_cast<size_t>(cap)) {
            keyTable.erase(cache.front().first);
            cache.pop_front();
        }
        cache.push_back({key, value});
        keyTable[key] = prev(cache.end());
    }
};

// 5. 最终组合：复用泛型 TTL 核心，每次操作整体加锁。
// get 返回副本，锁释放后不会暴露内部节点或引用。
template <typename Key, typename Value> class ThreadSafeLRUCacheTTL {
    GenericLRUCacheTTL<Key, Value> cache;
    mutex mu;

  public:
    explicit ThreadSafeLRUCacheTTL(int capacity) : cache(capacity) {}

    optional<Value> get(const Key &key) {
        lock_guard<mutex> lock(mu);
        return cache.get(key);
    }

    void put(const Key &key, Value value, int ttlSeconds) {
        lock_guard<mutex> lock(mu);
        cache.put(key, value, ttlSeconds);
    }
};

int main() {
    LRUCache basic(2);
    basic.put(1, 10);
    basic.put(2, 20);
    basic.get(1);
    basic.put(3, 30);
    cout << basic.get(2) << '\n'; // -1：按 LRU 淘汰

    LRUCacheTTL ttl(2);
    ttl.put(1, 100, 5);
    cout << ttl.get(1) << '\n';

    GenericLRUCacheTTL<string, string> generic(2);
    generic.put("name", "Alice", 5);
    cout << generic.get("name").value_or("missing") << '\n';

    ThreadSafeLRU concurrent(2);
    thread a([&] { concurrent.put(1, 10); });
    thread b([&] { concurrent.put(2, 20); });
    a.join();
    b.join();
    cout << concurrent.get(1).value_or(-1) << '\n';

    ThreadSafeLRUCacheTTL<string, string> combined(2);
    combined.put("name", "Alice", 5);
    cout << combined.get("name").value_or("missing") << '\n';
    return 0;
}
