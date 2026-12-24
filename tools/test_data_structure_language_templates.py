"""Verify the Go and Java examples extracted from the data-structure handbook."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
HANDBOOK = ROOT / "algorithms/02-数据结构.md"


def snippet(heading, language):
    section = HANDBOOK.read_text().split(heading, 1)[1]
    return re.search(r"```" + language + r"\n(.*?)\n```", section, re.S).group(1)


class DataStructureLanguageTests(unittest.TestCase):
    def test_go_cache_and_set(self):
        compiler = shutil.which("go")
        if compiler is None:
            self.skipTest("Go 1.18+ is unavailable")
        temporary_root = ROOT / ".agents"
        temporary_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="go-data-structures-", dir=temporary_root) as directory:
            work = Path(directory)
            code = snippet("### 12.4 Go 缓存递进", "go")
            code += "\n" + snippet("### 2.5 Go 泛型 Set", "go")
            (work / "containers.go").write_text(code)
            (work / "go.mod").write_text("module handbook\n\ngo 1.18\n")
            (work / "containers_test.go").write_text(r'''
package main

import (
    "sync"
    "testing"
)

func TestContainers(t *testing.T) {
    var set Set[string]
    if set.Len() != 0 || set.Contains("a") { t.Fatal("zero-value set") }
    set.Add("a"); set.Add("a"); set.Add("b")
    if set.Len() != 2 || len(set.Values()) != 2 { t.Fatal("set dedup") }
    set.Remove("a"); if set.Contains("a") { t.Fatal("set remove") }
    basic := NewLRUCache(2)
    basic.Put(1, 10); basic.Put(2, 20); basic.Get(1); basic.Put(3, 30)
    if _, ok := basic.Get(2); ok { t.Fatal("LRU eviction") }
    zero := NewLRUCache(0); zero.Put(1, 1)
    if _, ok := zero.Get(1); ok { t.Fatal("zero capacity") }
    now := int64(100)
    timed := NewLRUCacheTTL(2); timed.nowSeconds = func() int64 { return now }
    timed.Put(1, 10, 100); timed.Put(2, 20, 1); timed.Get(2)
    now = 101; timed.Put(3, 30, 10)
    if value, ok := timed.Get(1); !ok || value != 10 { t.Fatal("clean expired before evict") }
    if _, ok := timed.Get(2); ok { t.Fatal("expiry boundary") }
    now = 102; timed.Put(3, 31, 10); now = 111
    if value, ok := timed.Get(3); !ok || value != 31 { t.Fatal("reset TTL") }
    now = 112; if _, ok := timed.Get(3); ok { t.Fatal("Get must not renew TTL") }
    generic := NewGenericLRUCacheTTL[string, string](1)
    generic.nowSeconds = func() int64 { return now }
    generic.Put("key", "value", 1)
    if value, ok := generic.Get("key"); !ok || value != "value" { t.Fatal("generic value") }
    now++; if _, ok := generic.Get("key"); ok { t.Fatal("generic expiry") }
    shared := NewThreadSafeLRU(64)
    combined := NewThreadSafeLRUCacheTTL[int, int](64)
    combined.cache.nowSeconds = func() int64 { return 0 }
    var wg sync.WaitGroup
    for worker := 0; worker < 4; worker++ {
        wg.Add(1)
        go func(worker int) {
            defer wg.Done()
            for i := 0; i < 16; i++ {
                key := worker*16 + i
                shared.Put(key, key); combined.Put(key, key, 10)
                shared.Get(key); combined.Get(key)
            }
        }(worker)
    }
    wg.Wait()
    for key := 0; key < 64; key++ {
        if value, ok := shared.Get(key); !ok || value != key { t.Fatal("concurrent basic cache") }
        if value, ok := combined.Get(key); !ok || value != key { t.Fatal("concurrent TTL cache") }
    }
}
''')
            environment = dict(os.environ, GOCACHE=str(work / "cache"), GOPROXY="off", GOTOOLCHAIN="local")
            result = subprocess.run(
                [compiler, "test", "-race", "-count=1", "."], cwd=work,
                capture_output=True, text=True, timeout=180, env=environment,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_java_hash_set_key(self):
        compiler, runtime = shutil.which("javac"), shutil.which("java")
        if compiler is None or runtime is None:
            self.skipTest("Java JDK is unavailable")
        available = subprocess.run([compiler, "-version"], capture_output=True, text=True, timeout=20)
        if available.returncode != 0:
            self.skipTest("Java JDK is unavailable: javac launcher has no installed runtime")
        temporary_root = ROOT / ".agents"
        temporary_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="java-hash-set-", dir=temporary_root) as directory:
            work = Path(directory)
            (work / "HashSetKey.java").write_text(snippet("### 2.4 Java HashSet", "java"))
            (work / "Verify.java").write_text('''
import java.util.HashSet;
public class Verify {
    public static void main(String[] args) {
        HashSetKey a = new HashSetKey("shop", 1, "Alice");
        HashSetKey b = new HashSetKey("shop", 1, "Renamed");
        HashSetKey c = new HashSetKey("other", 1, "Alice");
        if (!a.equals(b) || a.hashCode() != b.hashCode() || a.equals(c) || a.equals(null))
            throw new AssertionError("identity contract");
        HashSet<HashSetKey> users = new HashSet<>();
        users.add(a); users.add(b); users.add(c);
        if (users.size() != 2 || !users.remove(b) || users.contains(a))
            throw new AssertionError("set lookup and removal");
    }
}
''')
            compiled = subprocess.run(
                [compiler, "HashSetKey.java", "Verify.java"], cwd=work,
                capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(compiled.returncode, 0, compiled.stdout + compiled.stderr)
            executed = subprocess.run(
                [runtime, "-cp", str(work), "Verify"], cwd=work,
                capture_output=True, text=True, timeout=30,
            )
            self.assertEqual(executed.returncode, 0, executed.stdout + executed.stderr)


if __name__ == "__main__":
    unittest.main()
