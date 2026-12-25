"""Verify independently extracted business and tooling examples."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest

from document_code import ROOT, code_examples, example_source


class BusinessHandbookTests(unittest.TestCase):
    def temporary_directory(self):
        temporary_root = ROOT / ".agents"
        temporary_root.mkdir(exist_ok=True)
        return tempfile.TemporaryDirectory(prefix="business-runtime-", dir=temporary_root)

    def run_checked(self, command, directory):
        result = subprocess.run(
            command, cwd=directory, capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result

    def test_python_examples_have_valid_syntax(self):
        # Check syntax without executing example code.
        for name, (language, source) in code_examples().items():
            if language == "python":
                with self.subTest(name=name):
                    compile(source, name, "exec")

    def test_cpp_examples_compile_and_demos_run(self):
        compiler = shutil.which(os.environ.get("CXX", "c++"))
        self.assertIsNotNone(compiler, "A C++17 compiler is required")
        with self.temporary_directory() as directory:
            work = Path(directory)
            for name, (language, _) in code_examples().items():
                if language != "cpp" or not name.endswith(".cc"):
                    continue
                with self.subTest(name=name):
                    source = example_source(name, expand_includes=True)
                    if not re.search(r"\bint main\s*\(", source):
                        source += "\nint main() {}\n"
                    (work / name).write_text(source)
                    self.run_checked(
                        [compiler, "-std=c++17", "-Wall", "-Wextra", "-pedantic-errors",
                         "-pthread", name, "-o", "example"], work,
                    )
                    self.run_checked([str(work / "example")], work)

    def test_flat_tree_structure_and_invalid_parents(self):
        compiler = shutil.which(os.environ.get("CXX", "c++"))
        self.assertIsNotNone(compiler, "A C++17 compiler is required")
        source = example_source("json_flat_tree.cc")
        source += r'''
#include <cassert>
int main() {
    Solution solution;
    auto empty = solution.buildForest({});
    assert(empty.nodes.empty() && empty.roots.empty());
    vector<Record> rows = {
        {2, 1, "child"}, {9, -1, "other"}, {1, -1, "root"},
        {3, 1, "sibling"}, {4, 2, "grandchild"}
    };
    auto forest = solution.buildForest(rows);
    assert((forest.roots == vector<size_t>{1, 2}));
    assert((forest.nodes[2].children == vector<size_t>{0, 3}));
    assert((forest.nodes[0].children == vector<size_t>{4}));
    assert(forest.nodes[4].name == "grandchild");
    assert(rows[0].parentId == 1 && rows[0].name == "child");
    for (const vector<Record> &invalid : vector<vector<Record>>{
        {{-1, -1, "reserved"}},
        {{1, -1, "a"}, {1, -1, "b"}},
        {{1, 2, "missing"}},
        {{1, 1, "self"}},
        {{1, 2, "a"}, {2, 1, "b"}},
        {{9, -1, "root"}, {1, 2, "a"}, {2, 3, "b"}, {3, 2, "c"}}
    }) {
        bool rejected = false;
        try { solution.buildForest(invalid); }
        catch (const invalid_argument &) { rejected = true; }
        assert(rejected);
    }
    // 子节点在前的多层链：验证递归父链校验和挂接。
    vector<Record> chain;
    for (int i = 0; i < 256; ++i) {
        chain.push_back({i, i == 255 ? -1 : i + 1, "node"});
    }
    auto deep = solution.buildForest(chain);
    assert((deep.roots == vector<size_t>{255}));
    for (size_t i = 1; i < deep.nodes.size(); ++i) {
        assert((deep.nodes[i].children == vector<size_t>{i - 1}));
    }
}
'''
        with self.temporary_directory() as directory:
            work = Path(directory)
            (work / "flat_tree_test.cc").write_text(source)
            self.run_checked(
                [compiler, "-std=c++17", "-Wall", "-Wextra", "-pedantic-errors",
                 "flat_tree_test.cc", "-o", "flat_tree_test"], work)
            self.run_checked([str(work / "flat_tree_test")], work)

    def test_shell_syntax(self):
        shell = shutil.which("bash")
        if not shell:
            self.skipTest("Bash is unavailable")
        with self.temporary_directory() as directory:
            work = Path(directory)
            for name, (language, source) in code_examples().items():
                if language == "bash":
                    with self.subTest(name=name):
                        (work / name).write_text(source)
                        self.run_checked([shell, "-n", name], work)

    def test_go_demo(self):
        runtime = shutil.which("go")
        if not runtime:
            self.skipTest("Go is unavailable")
        with self.temporary_directory() as directory:
            work = Path(directory)
            for name in ("go_slice_append.go", "coupon_distribution.go", "conversation_state_cache.go", "rate_limit_ip.go"):
                with self.subTest(name=name):
                    (work / name).write_text(example_source(name))
                    self.run_checked([runtime, "run", "-race", name], work)

    def test_go_design_patterns(self):
        runtime = shutil.which("go")
        if not runtime:
            self.skipTest("Go is unavailable")
        expected = {
            "factory_abstract.go": "Windows button\nWindows checkbox\nMac button\nMac checkbox\n",
            "factory_pattern.go": "use product A\nuse product B\nunknown product type\n",
            "singleton_pattern.go": "same instance: true\n",
            "strategy_pattern.go": "10000\n10200\n",
            "visitor_pattern.go": "book: Go basics\nvideo: Go interfaces\n",
            "proxy_pattern.go": "guest: permission denied\nreal service called\nadmin: confidential document\n",
        }
        with self.temporary_directory() as directory:
            work = Path(directory)
            for name, output in expected.items():
                with self.subTest(name=name):
                    (work / name).write_text(example_source(name))
                    result = self.run_checked([runtime, "run", "-race", name], work)
                    self.assertEqual(result.stdout, output)
            name = "decorator_pattern.go"
            (work / name).write_text(example_source(name))
            result = self.run_checked([runtime, "run", "-race", name], work)
            self.assertRegex(
                result.stdout,
                r"^before Hello\nafter Hello\nHello elapsed: [^\n]+\nHello Alice\n$",
            )
            (work / "strategy_test.go").write_text(r'''package main
import "testing"

func TestPricingBoundaries(t *testing.T) {
    maxCents := int64(1<<63 - 1)
    for _, cents := range []int64{0, 1, 9999, 10000, 12000, maxCents} {
        for _, points := range []int64{0, 1, 1500, 10000} {
            total, err := checkout(cents, RateDiscount{basisPoints: points})
            if err != nil || total < 0 || total > cents {
                t.Fatalf("invalid total: cents=%d points=%d total=%d err=%v", cents, points, total, err)
            }
            if points == 10000 && total != 0 { t.Fatal("full discount must produce zero") }
            if points == 0 && total != cents { t.Fatal("zero discount changed amount") }
        }
    }
    total, err := checkout(100, FlatDiscount{threshold: 0, reduction: 200})
    if err != nil || total != 0 { t.Fatal("flat discount must be capped") }
    total, err = checkout(100, FlatDiscount{threshold: 101, reduction: 50})
    if err != nil || total != 100 { t.Fatal("threshold not reached") }
    for _, strategy := range []PricingStrategy{
        RateDiscount{basisPoints: -1}, RateDiscount{basisPoints: 10001},
        FlatDiscount{threshold: -1}, FlatDiscount{reduction: -1},
    } {
        if _, err := checkout(100, strategy); err == nil { t.Fatal("invalid rule accepted") }
    }
    if _, err := checkout(-1, RateDiscount{}); err == nil { t.Fatal("negative amount accepted") }
}
''')
            self.run_checked(
                [runtime, "test", "-race", "strategy_pattern.go", "strategy_test.go"], work,
            )

    def test_conversation_cache_invalidation_and_snapshot(self):
        runtime = shutil.which("go")
        if not runtime:
            self.skipTest("Go is unavailable")
        with self.temporary_directory() as directory:
            work = Path(directory)
            (work / "conversation_state_cache.go").write_text(
                example_source("conversation_state_cache.go"))
            (work / "cache_test.go").write_text(r'''package main
import "testing"

func TestInvalidationAndIsolation(t *testing.T) {
    tracker, _ := NewConversationStateTracker(2)
    must := func(err error) { t.Helper(); if err != nil { t.Fatal(err) } }
    must(tracker.SetState("s", Path{"trip", "budget"}, 3000))
    root, err := tracker.GetState("s", nil); must(err)
    root.(map[string]any)["trip"].(map[string]any)["budget"] = float64(1)
    value, err := tracker.GetState("s", Path{"trip", "budget"}); must(err)
    if value != float64(3000) { t.Fatal("read leaked mutable state") }
    must(tracker.SetState("s", Path{"trip"}, map[string]any{"budget": 5000}))
    value, err = tracker.GetState("s", Path{"trip", "budget"}); must(err)
    if value != float64(5000) { t.Fatal("descendant cache was stale") }
    must(tracker.SetState("s", Path{"trip", "budget"}, 6000))
    root, err = tracker.GetState("s", nil); must(err)
    if root.(map[string]any)["trip"].(map[string]any)["budget"] != float64(6000) {
        t.Fatal("ancestor cache was stale")
    }
    // A 读取后，C 的加入应淘汰更久未使用的 B。
    tracker, _ = NewConversationStateTracker(2)
    must(tracker.SetState("s", nil, map[string]any{"a": 1, "b": 2, "c": 3}))
    for _, field := range []string{"a", "b", "a", "c"} {
        _, err := tracker.GetState("s", Path{field}); must(err)
    }
    if _, exists := tracker.cache[stateKey("s", Path{"b"})]; exists { t.Fatal("wrong LRU eviction") }
}

func TestConcurrentViewDoesNotRefillStaleResult(t *testing.T) {
    tracker, _ := NewConversationStateTracker(8)
    if err := tracker.SetState("s", Path{"budget"}, 3000); err != nil { t.Fatal(err) }
    started, resume := make(chan struct{}), make(chan struct{})
    calls := 0
    err := tracker.RegisterView("summary", []Path{{"budget"}}, func(values []any) (any, error) {
        calls++
        if calls == 1 { close(started); <-resume }
        return values[0], nil
    })
    if err != nil { t.Fatal(err) }
    type result struct { value any; err error }
    done := make(chan result)
    go func() { value, err := tracker.GetView("s", "summary"); done <- result{value, err} }()
    <-started
    if err := tracker.SetState("s", Path{"budget"}, 5000); err != nil { t.Fatal(err) }
    close(resume)
    old := <-done
    if old.err != nil || old.value != float64(3000) { t.Fatal("incorrect snapshot result", old) }
    value, err := tracker.GetView("s", "summary")
    if err != nil || value != float64(5000) { t.Fatal("stale result refilled", value, err) }
    if err := tracker.SetState("s", Path{"budget"}, 6000); err != nil { t.Fatal(err) }
    value, err = tracker.GetView("s", "summary")
    if err != nil || value != float64(6000) { t.Fatal("dependent view not invalidated") }
    tracker.DropSession("s")
    if _, err := tracker.GetView("s", "summary"); err == nil { t.Fatal("dropped session survived") }
}
''')
            self.run_checked(
                [runtime, "test", "-race", "conversation_state_cache.go", "cache_test.go"], work)

    def test_ip_rate_limiter_boundaries_and_concurrency(self):
        runtime = shutil.which("go")
        if not runtime:
            self.skipTest("Go is unavailable")
        with self.temporary_directory() as directory:
            work = Path(directory)
            (work / "rate_limit_ip.go").write_text(example_source("rate_limit_ip.go"))
            (work / "limiter_test.go").write_text(r'''package main
import (
    "sync"
    "sync/atomic"
    "testing"
    "time"
)
func TestSlidingWindow(t *testing.T) {
    if _, err := NewSlidingWindowRateLimiter(0, 10); err == nil { t.Fatal("invalid window accepted") }
    limiter, _ := NewSlidingWindowRateLimiter(defaultWindow, defaultLimit)
    for i := 0; i < 5; i++ {
        if ok, err := limiter.AllowN("a", 2); !ok || err != nil { t.Fatal(ok, err) }
    }
    if ok, err := limiter.AllowN("a", 1); ok || err != nil { t.Fatal("limit exceeded") }
    if ok, err := limiter.AllowN("b", 1); !ok || err != nil { t.Fatal("keys not independent") }
    if _, err := limiter.AllowN("", 1); err == nil { t.Fatal("empty key accepted") }
    if _, err := limiter.AllowN("a", 0); err == nil { t.Fatal("invalid count accepted") }
    if ok, _ := limiter.AllowN("a", int(^uint(0)>>1)); ok { t.Fatal("overflow bypass") }
    limiter.Stop()
    limiter.Stop()
}
func TestExpirationAndCleanup(t *testing.T) {
    limiter, _ := NewSlidingWindowRateLimiter(defaultWindow, defaultLimit)
    now := time.Now()
    cutoff := now.Add(-defaultWindow)
    records := []time.Time{cutoff.Add(-time.Second), cutoff, cutoff.Add(time.Nanosecond), now}
    remaining := limiter.pruneTimes(records, cutoff)
    if len(remaining) != 2 || !remaining[0].Equal(cutoff.Add(time.Nanosecond)) {
        t.Fatal("incorrect boundary pruning")
    }
    limiter.requests["idle"] = []time.Time{cutoff}
    limiter.requests["active"] = records
    limiter.CleanupKeys(now)
    if _, exists := limiter.requests["idle"]; exists { t.Fatal("idle key retained") }
    if len(limiter.requests["active"]) != 2 { t.Fatal("active records lost") }
    // 过期记录被清理后可以重新领取，整批超过剩余额度则全部拒绝。
    limiter.requests["expired"] = []time.Time{now.Add(-2 * defaultWindow)}
    if ok, _ := limiter.AllowN("expired", 10); !ok { t.Fatal("expired records counted") }
    limiter.requests["active"] = []time.Time{now, now}
    if ok, _ := limiter.AllowN("active", 9); ok { t.Fatal("partial batch allowed") }
    if len(limiter.requests["active"]) != 2 { t.Fatal("rejected batch recorded") }
}
func TestConcurrentLastSlot(t *testing.T) {
    limiter, _ := NewSlidingWindowRateLimiter(defaultWindow, defaultLimit)
    limiter.StartCleanup(time.Millisecond)
    defer limiter.Stop()
    var wg sync.WaitGroup
    var passed int32
    for i := 0; i < 100; i++ {
        wg.Add(1)
        go func() {
            defer wg.Done()
            ok, err := limiter.AllowN("same-ip", 1)
            if err != nil { t.Error(err) }
            if ok { atomic.AddInt32(&passed, 1) }
        }()
    }
    wg.Wait()
    if passed != 10 { t.Fatalf("passed=%d, want 10", passed) }
}
''')
            self.run_checked([runtime, "test", "-race", "rate_limit_ip.go", "limiter_test.go"], work)

    def test_java_demos(self):
        compiler, runtime = shutil.which("javac"), shutil.which("java")
        if not compiler or not runtime:
            self.skipTest("Java JDK is unavailable")
        if subprocess.run([compiler, "-version"], capture_output=True).returncode:
            self.skipTest("Java launcher has no installed JDK")
        with self.temporary_directory() as directory:
            work = Path(directory)
            names = []
            for name, (language, source) in code_examples().items():
                if language == "java":
                    (work / name).write_text(source)
                    names.append(name)
            self.run_checked([compiler, *names], work)
            for name in names:
                with self.subTest(name=name):
                    self.run_checked([runtime, Path(name).stem], work)
