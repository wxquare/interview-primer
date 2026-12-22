// 题目：不用现成哈希表，用数组实现 Map。练习约定：int 键值。
// 线性探测、墓碑删除、负载因子约 0.7 扩容。平均 O(1)，最坏 O(n)，空间 O(容量)。
// 运行：g++ -std=c++17 map_open_addressing.cc -o map && ./map
#include <functional>
#include <iostream>
#include <optional>
#include <stdexcept>
#include <vector>

using namespace std;
class ArrayMap {
    enum class State { Empty, Occupied, Deleted };
    struct Slot {
        int key = 0, value = 0;
        State state = State::Empty;
    };
    vector<Slot> slots;
    size_t itemCount = 0, used = 0; // used 含墓碑，防止删插后探测链无限增长。
    size_t locate(int key) const {
        auto start = hash<int>{}(key) % slots.size();
        for (size_t step = 0; step < slots.size(); ++step) {
            auto pos = (start + step) % slots.size();
            if (slots[pos].state == State::Empty)
                break;
            if (slots[pos].state == State::Occupied && slots[pos].key == key)
                return pos;
        }
        return slots.size();
    }
    void insertNew(int key, int value) {
        auto start = hash<int>{}(key) % slots.size();
        for (size_t step = 0; step < slots.size(); ++step) {
            auto &slot = slots[(start + step) % slots.size()];
            if (slot.state != State::Occupied) {
                if (slot.state == State::Empty)
                    ++used;
                slot = {key, value, State::Occupied};
                ++itemCount;
                return;
            }
        }
        throw logic_error("table full");
    }
    void rehash(size_t capacity) {
        ArrayMap fresh(capacity);
        for (const auto &slot : slots)
            if (slot.state == State::Occupied)
                fresh.insertNew(slot.key, slot.value);
        slots.swap(fresh.slots);
        itemCount = fresh.itemCount;
        used = fresh.used;
    }

  public:
    explicit ArrayMap(size_t capacity = 8) : slots(capacity) {
        if (!capacity)
            throw invalid_argument("zero capacity");
    }
    void put(int key, int value) {
        auto pos = locate(key);
        if (pos != slots.size()) {
            slots[pos].value = value;
            return;
        }
        if (static_cast<double>(used + 1) / slots.size() > 0.7)
            rehash(slots.size() * 2);
        insertNew(key, value);
    }
    optional<int> get(int key) const {
        auto pos = locate(key);
        return pos == slots.size() ? nullopt : optional<int>(slots[pos].value);
    }
    bool erase(int key) {
        auto pos = locate(key);
        if (pos == slots.size())
            return false;
        slots[pos].state = State::Deleted;
        --itemCount;
        return true;
    }
    size_t size() const {
        return itemCount;
    }
};
int main() {
    ArrayMap map;
    map.put(1, 10);
    map.put(9, 90);
    map.erase(1);
    cout << map.get(9).value_or(-1) << '\n';
}
