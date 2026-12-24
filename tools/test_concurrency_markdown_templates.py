"""Compile and exercise the authoritative C++, Go and Java concurrency snippets."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
HANDBOOK = ROOT / "algorithms/08-并发与同步.md"


def snippets(language):
    return re.findall(r"```" + language + r"\n(.*?)\n```", HANDBOOK.read_text(), re.S)


CPP_HARNESS = r'''
int main() {
    std::string output;
    FooBar alternate(20);
    std::thread a([&] { alternate.foo([&] { output += 'f'; }); });
    std::thread b([&] { alternate.bar([&] { output += 'b'; }); });
    a.join(); b.join();
    std::string expected;
    for (int i = 0; i < 20; ++i) expected += "fb";
    assert(output == expected);

    BlockingQueue bounded(1);
    assert(bounded.push(1));
    auto blockedProducer = std::async(std::launch::async, [&] { return bounded.push(2); });
    bounded.close(); bounded.close();
    assert(blockedProducer.wait_for(std::chrono::seconds(2)) == std::future_status::ready);
    assert(!blockedProducer.get());
    int value = 0;
    assert(bounded.pop(value) && value == 1 && !bounded.pop(value));
    BlockingQueue empty(1);
    auto blockedConsumer = std::async(std::launch::async, [&] { int v; return empty.pop(v); });
    empty.close();
    assert(blockedConsumer.wait_for(std::chrono::seconds(2)) == std::future_status::ready);
    assert(!blockedConsumer.get());

    ThreadSafeQueueTwoStacks<int> queue;
    assert(queue.push(1) && queue.push(2));
    assert(queue.tryPop(value) && value == 1); assert(queue.push(3));
    queue.close(); queue.close(); assert(!queue.push(4));
    assert(queue.waitPop(value) && value == 2);
    assert(queue.waitPop(value) && value == 3 && !queue.waitPop(value));
    ThreadSafeQueueTwoStacks<int> concurrent;
    std::vector<std::vector<int>> received(4);
    std::vector<std::thread> producers, consumers;
    for (int c = 0; c < 4; ++c)
        consumers.emplace_back([&,c] { int v; while (concurrent.waitPop(v)) received[c].push_back(v); });
    for (int p = 0; p < 4; ++p)
        producers.emplace_back([&,p] { for (int i = 0; i < 100; ++i) assert(concurrent.push(p*100+i)); });
    for (auto& worker : producers) worker.join();
    concurrent.close();
    for (auto& worker : consumers) worker.join();
    std::vector<int> all;
    for (const auto& part : received) all.insert(all.end(), part.begin(), part.end());
    std::sort(all.begin(), all.end()); assert(all.size() == 400);
    for (int i = 0; i < 400; ++i) assert(all[i] == i);

    Counter counter;
    std::vector<std::thread> workers;
    for (int w = 0; w < 4; ++w)
        workers.emplace_back([&] { for (int i = 0; i < 1000; ++i) counter.increment(); });
    for (auto& worker : workers) worker.join(); assert(counter.get() == 4000);
    std::vector<std::atomic<int>> visits(30);
    std::vector<std::function<void()>> jobs;
    for (int i = 0; i < 30; ++i) {
        visits[i] = 0;
        jobs.push_back([&,i] { ++visits[i]; if (i == 7) throw std::runtime_error("expected"); });
    }
    auto errors = runBatch(jobs, 4);
    for (int i = 0; i < 30; ++i) assert(visits[i] == 1 && bool(errors[i]) == (i == 7));
    assert(runBatch({}, 3).empty());

    ReadWriteLock rw;
    int shared = 0;
    std::atomic<int> reading{0}, writing{0}; workers.clear();
    for (int w = 0; w < 4; ++w)
        workers.emplace_back([&] {
            for (int i = 0; i < 100; ++i) {
                rw.wLock(); assert(reading == 0 && writing.fetch_add(1) == 0);
                ++shared; --writing; rw.wUnlock();
                rw.rLock(); ++reading; assert(writing == 0 && shared > 0);
                --reading; rw.rUnlock();
            }
        });
    for (auto& worker : workers) worker.join(); assert(shared == 400);
    SharedValue standard; standard.set(42); assert(standard.get() == 42);
    char name[] = "demo"; char* argv[] = {name};
    assert(deadlockDemo(1, argv) == 0);
}
'''


GO_HARNESS = r'''
package main

import (
    "context"
    "errors"
    "fmt"
    "reflect"
    "sort"
    "strings"
    "sync"
    "sync/atomic"
    "testing"
    "time"
)

func TestOrderingAndGroups(t *testing.T) {
    var output strings.Builder
    RunOrdered(100, []func(){func(){output.WriteByte('1')}, func(){output.WriteByte('2')}, func(){output.WriteByte('3')}})
    if output.String() != strings.Repeat("123",100) { t.Fatal("round order") }
    RunOrdered(0, []func(){func(){t.Fatal("zero rounds")}})
    var tokens []string
    var values []int
    for i:=1; i<=15; i++ { values=append(values,i) }
    actions := []func(int){
        func(int){tokens=append(tokens,"fizzbuzz")},
        func(int){tokens=append(tokens,"fizz")},
        func(int){tokens=append(tokens,"buzz")},
        func(value int){tokens=append(tokens,fmt.Sprint(value))},
    }
    RunClassified(values,actions,func(value int) int {
        if value%15==0{return 0}; if value%3==0{return 1}; if value%5==0{return 2}; return 3
    })
    if strings.Join(tokens,",")!="1,2,fizz,4,buzz,fizz,7,8,fizz,buzz,11,fizz,13,14,fizzbuzz" {t.Fatal(tokens)}
    h:=NewH2O(); var mu sync.Mutex; var atoms []byte; var wg sync.WaitGroup
    release:=func(atom byte) func(){ return func(){mu.Lock(); atoms=append(atoms,atom); mu.Unlock()} }
    for i:=0; i<20; i++ {wg.Add(1); go func(){defer wg.Done(); h.Hydrogen(release('H'))}()}
    for i:=0; i<10; i++ {wg.Add(1); go func(){defer wg.Done(); h.Oxygen(release('O'))}()}
    wg.Wait()
    for i:=0; i<len(atoms); i+=3 { if strings.Count(string(atoms[i:i+3]),"H")!=2 {t.Fatal("group boundary",string(atoms))} }
    var philosophers DiningPhilosophers
    var using [5]bool
    noop:=func(){}
    for id:=0; id<5; id++ {wg.Add(1); go func(id int){defer wg.Done(); for i:=0;i<20;i++{
        pick:=func(fork int)func(){return func(){mu.Lock();defer mu.Unlock();if using[fork]{t.Error("fork conflict")};using[fork]=true}}
        put:=func(fork int)func(){return func(){mu.Lock();defer mu.Unlock();if !using[fork]{t.Error("unowned fork")};using[fork]=false}}
        philosophers.WantsToEat(id,pick(id),pick((id+1)%5),noop,put(id),put((id+1)%5))
    }}(id)}
    wg.Wait()
}

func TestQueues(t *testing.T) {
    q:=NewBoundedQueue(1); q.Put(1); pushed:=make(chan bool,1)
    go func(){pushed<-q.Put(2)}(); q.Close(); q.Close()
    if <-pushed {t.Fatal("closed producer")}
    if v,ok:=q.Get(); !ok || v!=1 {t.Fatal("drain")}; if _,ok:=q.Get();ok {t.Fatal("closed empty")}
    empty:=NewBoundedQueue(1); popped:=make(chan bool,1)
    go func(){_,ok:=empty.Get();popped<-ok}(); empty.Close(); if <-popped{t.Fatal("empty close")}
    dual:=NewThreadSafeQueueTwoStacks()
    dual.Push(1);dual.Push(2);if v,ok:=dual.TryPop();!ok||v!=1{t.Fatal("FIFO")}
    dual.Push(3);dual.Close();dual.Close();if dual.Push(4){t.Fatal("closed push")}
    for _,expected:=range []int{2,3}{if v,ok:=dual.WaitPop();!ok||v!=expected{t.Fatal("dual drain")}}
    if _,ok:=dual.WaitPop();ok||!dual.Empty(){t.Fatal("dual close")}
    queue:=NewThreadSafeQueueTwoStacks(); var wg, producers sync.WaitGroup
    parts:=make([][]int,4)
    for c:=0;c<4;c++ {wg.Add(1);go func(c int){defer wg.Done();for{v,ok:=queue.WaitPop();if !ok{return};parts[c]=append(parts[c],v)}}(c)}
    for p:=0;p<4;p++ {producers.Add(1);go func(p int){defer producers.Done();for i:=0;i<100;i++{queue.Push(p*100+i)}}(p)}
    producers.Wait();queue.Close();wg.Wait();var all []int
    for _,part:=range parts{all=append(all,part...)};sort.Ints(all)
    if len(all)!=400{t.Fatal("lost data")};for i,v:=range all{if v!=i{t.Fatal("duplicate or missing")}}
    water:=NewWatermarkQueue(2,1);water.Put(0);water.Put(1);water.Put(2)
    water.mu.Lock();paused:=water.paused;water.mu.Unlock();if !paused{t.Fatal("high watermark")}
    if v,_:=water.Get();v!=0{t.Fatal("water FIFO")}
    water.mu.Lock();paused=water.paused;water.mu.Unlock();if !paused{t.Fatal("resumed before low")}
    water.Get(); water.mu.Lock();paused=water.paused;water.mu.Unlock();if paused{t.Fatal("low watermark")}
    water.Put(3);water.Close();if water.Put(4){t.Fatal("water close")}
    for _,expected:=range []int{2,3}{v,ok:=water.Get();if !ok||v!=expected{t.Fatal("water drain")}}
    if _,ok:=water.Get();ok{t.Fatal("water empty")}
}

func TestTasksAndCounters(t *testing.T) {
    var running,maxRunning atomic.Int64
    enter:=func(){now:=running.Add(1);for old:=maxRunning.Load();now>old;old=maxRunning.Load(){if maxRunning.CompareAndSwap(old,now){break}}}
    jobs:=make([]Job,40);var visits [40]atomic.Int64
    for i:=range jobs{i:=i;jobs[i]=func(context.Context)error{enter();defer running.Add(-1);visits[i].Add(1);if i==7{panic("expected")};return nil}}
    results,err:=RunPool(context.Background(),4,2,jobs)
    if err!=nil||results[7]==nil||maxRunning.Load()>4{t.Fatal("pool contract")}
    for i:=range visits{if visits[i].Load()!=1{t.Fatal("task missing")}}
    ctx,cancel:=context.WithCancel(context.Background());cancel()
    results,err=RunPool(ctx,2,0,[]Job{func(context.Context)error{t.Error("cancelled task ran");return nil}})
    if !errors.Is(err,context.Canceled)||results[0]==nil{t.Fatal("pool cancellation")}
    tasks:=make([]func()error,30)
    for i:=range tasks{tasks[i]=func()error{enter();defer running.Add(-1);return nil}}
    maxRunning.Store(0);if len(Execute(tasks))!=30||maxRunning.Load()>10{t.Fatal("executor limit")}
    count,failures,err:=RunBatch(context.Background(),[]Task{func(context.Context)error{return nil}})
    if count!=1||len(failures)!=0||err!=nil{t.Fatal("batch success")}
    // This is a pre-cancelled deadline test; no sleeps establish execution order.
    expired,stop:=context.WithDeadline(context.Background(),time.Now().Add(-time.Second));defer stop()
    _,_,err=RunBatch(expired,[]Task{func(ctx context.Context)error{return ctx.Err()}})
    if !errors.Is(err,context.DeadlineExceeded){t.Fatal("batch deadline")}
    parent,cancelBatch:=context.WithCancel(context.Background())
    started,exited:=make(chan struct{}),make(chan struct{})
    returned:=make(chan error,1)
    go func(){_,_,err:=RunBatch(parent,[]Task{func(ctx context.Context)error{
        close(started);defer close(exited);<-ctx.Done();return ctx.Err()
    }});returned<-err}()
    <-started;cancelBatch()
    if !errors.Is(<-returned,context.Canceled){t.Fatal("in-flight batch cancellation")};<-exited
    summary:=AvailablePayments(context.Background(),[]string{"balance","bad","balance","disabled"},2,func(ctx context.Context,kind string)(bool,error){
        if kind=="bad"{return false,errors.New("remote failure")};return kind=="balance",nil
    })
    if summary.Completed!=3||summary.Errors["bad"]==nil||!reflect.DeepEqual(summary.Available,[]string{"balance"}){t.Fatal(summary)}
    var emitted []int;next:=0
    ProduceFive(func()int{next++;return next},func(v int){emitted=append(emitted,v)})
    if !reflect.DeepEqual(emitted,[]int{1,2,3,4,5}){t.Fatal(emitted)}
    if SumParallel([]int{1,2,3,4,5},3,4)!=15{t.Fatal("parallel sum")}
    var a AtomicCounter;var m MutexCounter;c:=NewChanCounter();var wg sync.WaitGroup
    for w:=0;w<4;w++{wg.Add(1);go func(){defer wg.Done();for i:=0;i<100;i++{a.Inc();m.Inc();c.Inc()}}()}
    wg.Wait();if a.Value()!=400||m.Value()!=400||c.Value()!=400{t.Fatal("counter total")};c.Close()
}
'''


class ConcurrencyHandbookTests(unittest.TestCase):
    def run_checked(self, command, work, timeout=60, environment=None):
        result = subprocess.run(command, cwd=work, capture_output=True, text=True,
                                timeout=timeout, env=environment)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def temporary_directory(self, prefix):
        location = ROOT / ".agents"
        location.mkdir(exist_ok=True)
        return tempfile.TemporaryDirectory(prefix=prefix, dir=location)

    def test_cpp_models(self):
        compiler = shutil.which("c++")
        self.assertIsNotNone(compiler, "A C++17 compiler is required")
        headers = "algorithm array atomic cassert chrono condition_variable cstdint exception functional future iostream mutex queue shared_mutex stack stdexcept string thread utility vector"
        source = "".join(f"#include <{header}>\n" for header in headers.split())
        source += "\n".join(snippets("cpp")) + CPP_HARNESS
        with self.temporary_directory("concurrency-cpp-") as directory:
            work = Path(directory)
            (work / "driver.cc").write_text(source)
            self.run_checked([compiler, "-std=c++17", "-pthread", "-pedantic-errors",
                              "-fsanitize=undefined", "driver.cc", "-o", "driver"], work)
            self.run_checked([str(work / "driver")], work, timeout=20,
                             environment=dict(os.environ, UBSAN_OPTIONS="halt_on_error=1"))

    def test_go_models_with_race_detector(self):
        compiler = shutil.which("go")
        if compiler is None:
            self.skipTest("Go 1.19+ is unavailable")
        imports, bodies = set(), []
        for code in snippets("go"):
            code = re.sub(r"^package main\s*", "", code)
            match = re.search(r"import (\(.*?\)|\"[^\"]+\")", code, re.S)
            if match:
                imports.update(re.findall(r'"([^"]+)"', match[1]))
                code = code[:match.start()] + code[match.end():]
            bodies.append(code)
        source = "package main\nimport (\n" + "".join(f'"{name}"\n' for name in sorted(imports)) + ")\n"
        source += "\n".join(bodies)
        with self.temporary_directory("concurrency-go-") as directory:
            work = Path(directory)
            (work / "go.mod").write_text("module concurrencyhandbook\n\ngo 1.19\n")
            (work / "models.go").write_text(source)
            (work / "models_test.go").write_text(GO_HARNESS)
            environment = dict(os.environ, GOCACHE=str(work / "cache"), GOPROXY="off", GOTOOLCHAIN="local")
            self.run_checked([compiler, "test", "-race", "-timeout=20s", "-count=1", "."],
                             work, timeout=180, environment=environment)

    def test_java_locks(self):
        compiler, runtime = shutil.which("javac"), shutil.which("java")
        if compiler is None or runtime is None:
            self.skipTest("Java JDK is unavailable")
        available = subprocess.run([compiler, "-version"], capture_output=True, text=True, timeout=20)
        if available.returncode != 0:
            self.skipTest("Java JDK is unavailable: launcher has no installed runtime")
        with self.temporary_directory("concurrency-java-") as directory:
            work = Path(directory)
            for code in snippets("java"):
                name = re.search(r"public final class (\w+)", code)[1]
                (work / (name + ".java")).write_text(code)
            (work / "Verify.java").write_text('''
import java.util.concurrent.TimeUnit;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.locks.Condition;
public class Verify {
    public static void main(String[] args) throws Exception {
        AqsFairReentrantLock lock = new AqsFairReentrantLock();
        java.util.concurrent.atomic.AtomicReference<Throwable> failure = new java.util.concurrent.atomic.AtomicReference<>();
        lock.lock(); lock.lock();
        Thread other = new Thread(() -> { if (lock.tryLock()) failure.set(new AssertionError("reentry owner")); });
        other.start(); other.join();
        if (failure.get() != null) throw new AssertionError(failure.get());
        lock.unlock(); lock.unlock();
        if (!lock.tryLock(1, TimeUnit.SECONDS)) throw new AssertionError("timed acquire");
        lock.unlock();
        Condition condition = lock.newCondition();
        CountDownLatch waiting = new CountDownLatch(1);
        boolean[] ready = {false};
        Thread waiter = new Thread(() -> {
            lock.lock();
            try { waiting.countDown(); while (!ready[0]) condition.await(); }
            catch (InterruptedException error) { failure.set(error); }
            finally { lock.unlock(); }
        });
        waiter.start(); waiting.await(); lock.lock();
        try { ready[0] = true; condition.signal(); } finally { lock.unlock(); }
        waiter.join(2000); if (waiter.isAlive()) throw new AssertionError("condition exit");
        if (failure.get() != null) throw new AssertionError(failure.get());
        try { lock.unlock(); throw new AssertionError("unowned unlock"); }
        catch (IllegalMonitorStateException expected) { }
        try { new MysqlReentrantLock(null, "x"); throw new AssertionError("null source"); }
        catch (NullPointerException expected) { }
    }
}
''')
            self.run_checked([compiler, "AqsFairReentrantLock.java", "MysqlReentrantLock.java", "Verify.java"], work)
            self.run_checked([runtime, "-cp", str(work), "Verify"], work, timeout=20)


if __name__ == "__main__":
    unittest.main()
