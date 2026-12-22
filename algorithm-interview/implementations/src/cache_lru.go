// LRU 递进学习（Go 1.18+）：基础版 → TTL → 泛型 TTL → 线程安全 → 组合版。
// 双向链表头部最久未使用、尾部最近使用；get/put 基础版平均 O(1)。
// TTL 为正整数秒，使用秒级 Unix 时间戳，受系统时间调整影响且精度为秒。
// TTL 版 get 不续期，put 重置 TTL 并先清理所有过期项，put 为 O(capacity)。
// 前三个版本不支持并发；所有版本初始化后不可复制，需通过指针使用。
// 运行：go run -race algorithm-interview/implementations/src/cache_lru.go
package main

import (
	"container/list"
	"fmt"
	"sync"
	"time"
)

// 1. 基础版：map 保存节点，链表维护使用顺序。
type lruEntry struct {
	key, value int
}

type LRUCache struct {
	cache    *list.List
	keyTable map[int]*list.Element
	cap      int
}

func NewLRUCache(capacity int) *LRUCache {
	if capacity < 0 {
		panic("negative capacity")
	}
	return &LRUCache{cache: list.New(), keyTable: make(map[int]*list.Element), cap: capacity}
}

// Get 返回值和是否命中；用 bool 区分未命中和缓存的零值。
func (q *LRUCache) Get(key int) (int, bool) {
	node, ok := q.keyTable[key]
	if !ok {
		return 0, false
	}
	q.cache.MoveToBack(node)
	return node.Value.(lruEntry).value, true
}

func (q *LRUCache) Put(key, value int) {
	if q.cap == 0 {
		return
	}
	if node, ok := q.keyTable[key]; ok {
		node.Value = lruEntry{key, value}
		q.cache.MoveToBack(node)
		return
	}
	if q.cache.Len() == q.cap {
		oldest := q.cache.Front()
		delete(q.keyTable, oldest.Value.(lruEntry).key)
		q.cache.Remove(oldest)
	}
	q.keyTable[key] = q.cache.PushBack(lruEntry{key, value})
}

// 2. TTL 版：每个节点增加到期时间；TTL 不随 Get 续期。
type ttlEntry struct {
	key, value     int
	expiresSeconds int64
}

type LRUCacheTTL struct {
	cache    *list.List
	keyTable map[int]*list.Element
	cap      int
}

func NewLRUCacheTTL(capacity int) *LRUCacheTTL {
	return &LRUCacheTTL{cache: list.New(), keyTable: make(map[int]*list.Element), cap: capacity}
}

func (q *LRUCacheTTL) Get(key int) (int, bool) {
	node, ok := q.keyTable[key]
	if !ok {
		return 0, false
	}
	entry := node.Value.(ttlEntry)
	if entry.expiresSeconds <= time.Now().Unix() {
		delete(q.keyTable, key)
		q.cache.Remove(node)
		return 0, false
	}
	q.cache.MoveToBack(node)
	return entry.value, true
}

func (q *LRUCacheTTL) Put(key, value int, ttlSeconds int) {
	if ttlSeconds <= 0 {
		panic("TTL must be positive")
	}
	if q.cap <= 0 {
		return
	}
	nowSeconds := time.Now().Unix()
	// 过期时间与 LRU 顺序无关，写入前扫描全部节点。
	for node := q.cache.Front(); node != nil; {
		next := node.Next()
		entry := node.Value.(ttlEntry)
		if entry.expiresSeconds <= nowSeconds {
			delete(q.keyTable, entry.key)
			q.cache.Remove(node)
		}
		node = next
	}
	entry := ttlEntry{key, value, nowSeconds + int64(ttlSeconds)}
	if node, ok := q.keyTable[key]; ok {
		node.Value = entry
		q.cache.MoveToBack(node)
		return
	}
	if q.cache.Len() == q.cap {
		oldest := q.cache.Front()
		delete(q.keyTable, oldest.Value.(ttlEntry).key)
		q.cache.Remove(oldest)
	}
	q.keyTable[key] = q.cache.PushBack(entry)
}

// 3. 泛型 TTL 版：K 必须可比较，才能作为 map 的键。
type genericTTLEntry[K comparable, V any] struct {
	key            K
	value          V
	expiresSeconds int64
}

type GenericLRUCacheTTL[K comparable, V any] struct {
	cache    *list.List
	keyTable map[K]*list.Element
	cap      int
}

func NewGenericLRUCacheTTL[K comparable, V any](capacity int) *GenericLRUCacheTTL[K, V] {
	return &GenericLRUCacheTTL[K, V]{cache: list.New(), keyTable: make(map[K]*list.Element), cap: capacity}
}

func (q *GenericLRUCacheTTL[K, V]) Get(key K) (V, bool) {
	var zero V
	node, ok := q.keyTable[key]
	if !ok {
		return zero, false
	}
	entry := node.Value.(genericTTLEntry[K, V])
	if entry.expiresSeconds <= time.Now().Unix() {
		delete(q.keyTable, key)
		q.cache.Remove(node)
		return zero, false
	}
	q.cache.MoveToBack(node)
	return entry.value, true
}

func (q *GenericLRUCacheTTL[K, V]) Put(key K, value V, ttlSeconds int) {
	if ttlSeconds <= 0 {
		panic("TTL must be positive")
	}
	if q.cap <= 0 {
		return
	}
	nowSeconds := time.Now().Unix()
	for node := q.cache.Front(); node != nil; {
		next := node.Next()
		entry := node.Value.(genericTTLEntry[K, V])
		if entry.expiresSeconds <= nowSeconds {
			delete(q.keyTable, entry.key)
			q.cache.Remove(node)
		}
		node = next
	}
	entry := genericTTLEntry[K, V]{key, value, nowSeconds + int64(ttlSeconds)}
	if node, ok := q.keyTable[key]; ok {
		node.Value = entry
		q.cache.MoveToBack(node)
		return
	}
	if q.cache.Len() == q.cap {
		oldest := q.cache.Front()
		delete(q.keyTable, oldest.Value.(genericTTLEntry[K, V]).key)
		q.cache.Remove(oldest)
	}
	q.keyTable[key] = q.cache.PushBack(entry)
}

// 4. 线程安全基础版：Get 也会移动链表节点，因此同样需要加锁。
type ThreadSafeLRU struct {
	mu    sync.Mutex
	cache *LRUCache
}

func NewThreadSafeLRU(capacity int) *ThreadSafeLRU {
	return &ThreadSafeLRU{cache: NewLRUCache(capacity)}
}

func (q *ThreadSafeLRU) Get(key int) (int, bool) {
	q.mu.Lock()
	defer q.mu.Unlock()
	return q.cache.Get(key)
}

func (q *ThreadSafeLRU) Put(key, value int) {
	q.mu.Lock()
	defer q.mu.Unlock()
	q.cache.Put(key, value)
}

// 5. 泛型 + TTL + 线程安全：锁覆盖整个 Get / Put 操作。
// 返回值按 Go 赋值语义复制；若 V 含指针、切片或 map，引用的数据仍需调用方同步。
type ThreadSafeLRUCacheTTL[K comparable, V any] struct {
	mu    sync.Mutex
	cache *GenericLRUCacheTTL[K, V]
}

func NewThreadSafeLRUCacheTTL[K comparable, V any](capacity int) *ThreadSafeLRUCacheTTL[K, V] {
	return &ThreadSafeLRUCacheTTL[K, V]{cache: NewGenericLRUCacheTTL[K, V](capacity)}
}

func (q *ThreadSafeLRUCacheTTL[K, V]) Get(key K) (V, bool) {
	q.mu.Lock()
	defer q.mu.Unlock()
	return q.cache.Get(key)
}

func (q *ThreadSafeLRUCacheTTL[K, V]) Put(key K, value V, ttlSeconds int) {
	q.mu.Lock()
	defer q.mu.Unlock()
	q.cache.Put(key, value, ttlSeconds)
}

func main() {
	basic := NewLRUCache(2)
	basic.Put(1, 10)
	basic.Put(2, 20)
	basic.Get(1)
	basic.Put(3, 30)
	_, ok := basic.Get(2)
	fmt.Println("基础版，键 2 存在：", ok)

	ttl := NewLRUCacheTTL(2)
	ttl.Put(1, 100, 5)
	value, ok := ttl.Get(1)
	fmt.Println("TTL 版：", value, ok)

	generic := NewGenericLRUCacheTTL[string, string](2)
	generic.Put("name", "Alice", 5)
	name, ok := generic.Get("name")
	fmt.Println("泛型 TTL 版：", name, ok)

	concurrent := NewThreadSafeLRU(2)
	combined := NewThreadSafeLRUCacheTTL[string, int](2)
	var wg sync.WaitGroup
	wg.Add(2)
	go func() { defer wg.Done(); concurrent.Put(1, 10); combined.Put("one", 1, 5) }()
	go func() { defer wg.Done(); concurrent.Put(2, 20); combined.Put("two", 2, 5) }()
	wg.Wait()
	value, ok = concurrent.Get(1)
	fmt.Println("线程安全版：", value, ok)
	count, ok := combined.Get("one")
	fmt.Println("线程安全泛型 TTL 版：", count, ok)
}
