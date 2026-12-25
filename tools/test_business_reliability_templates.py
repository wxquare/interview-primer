"""Exercise invariants in the six business-state handbook examples."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from document_code import ROOT, example_source


class BusinessReliabilityTests(unittest.TestCase):
    def verify(self, filename, body):
        compiler = shutil.which(os.environ.get("CXX", "c++"))
        self.assertIsNotNone(compiler, "A C++17 compiler is required")
        temporary_root = ROOT / ".agents"
        temporary_root.mkdir(exist_ok=True)
        source = (
            "#define main handbookDemo\n"
            + example_source(filename)
            + "\n#undef main\n"
            + body
        )
        with tempfile.TemporaryDirectory(prefix="business-state-", dir=temporary_root) as directory:
            work = Path(directory)
            (work / "test.cc").write_text(source, encoding="utf-8")
            for command in (
                [compiler, "-std=c++17", "-Wall", "-Wextra", "-pedantic-errors",
                 "-pthread", "test.cc", "-o", "test"],
                [str(work / "test")],
            ):
                result = subprocess.run(command, cwd=work, capture_output=True,
                                        text=True, timeout=60)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_concurrent_idempotency_and_fixed_rejection(self):
        self.verify("business_idempotency.cc", r'''
#include <thread>
#include <vector>
int main() {
    IdempotentAccount account(100);
    std::vector<std::thread> workers;
    for (int i = 0; i < 24; ++i) {
        workers.emplace_back([&] { assert(account.chargeConcurrent("same", 80)); });
    }
    for (auto &worker : workers) { worker.join(); }
    assert(account.charge("rest", 20));
    assert(!account.charge("empty", 1));
    IdempotentAccount rejected(10);
    assert(!rejected.charge("fixed", 11));
    assert(rejected.charge("other", 1));
    assert(!rejected.charge("fixed", 11));
    bool conflict = false;
    try { account.charge("same", 1); }
    catch (const std::invalid_argument &) { conflict = true; }
    assert(conflict);
    bool invalid = false;
    try { account.charge("bad", 0); }
    catch (const std::invalid_argument &) { invalid = true; }
    assert(invalid);
}
''')

    def test_reservation_capacity_and_terminal_exclusion(self):
        self.verify("business_reservation.cc", r'''
int main() {
    ReservationPool pool(5);
    assert(pool.reserve("a", 3));
    assert(!pool.reserve("b", 3));
    assert(pool.release("a"));
    assert(pool.release("a"));
    assert(!pool.reserve("b", 3)); // 保存的拒绝不随余量变化。
    assert(pool.reserve("a", 3)); // 不重新扣减。
    assert(pool.reserve("c", 5));
    assert(pool.confirm("c"));
    assert(pool.confirm("c"));
    assert(!pool.release("c"));
    assert(!pool.reserve("d", 1));
    assert(!pool.confirm("missing"));
    assert(!pool.release("missing"));
    bool conflict = false;
    try { pool.reserve("c", 4); }
    catch (const std::invalid_argument &) { conflict = true; }
    assert(conflict);
}
''')

    def test_lease_expiry_renewal_and_stale_owner(self):
        self.verify("business_lease.cc", r'''
int main() {
    LeasedTask task;
    assert(!task.complete(0, 0));
    auto a = task.claim(0, 10);
    assert(a);
    assert(!task.claim(9, 10));
    assert(!task.renew(*a, 10, 10));
    assert(!task.complete(*a, 10));
    auto b = task.claim(10, 10);
    assert(b && *a != *b);
    assert(!task.renew(*a, 11, 10));
    assert(!task.complete(*a, 11));
    assert(task.renew(*b, 19, 10));
    assert(!task.claim(20, 10));
    assert(task.complete(*b, 28));
    assert(!task.claim(29, 10));
}
''')

    def test_outbox_duplicate_delivery_and_business_creation(self):
        self.verify("business_outbox.cc", r'''
int main() {
    Store store;
    createOrder(store, "a");
    createOrder(store, "a");
    createOrder(store, "b");
    assert(store.orders.size() == 2 && store.outbox.size() == 2);
    Consumer consumer;
    for (const auto &entry : store.outbox) {
        assert(!entry.second.sent);
        assert(consumer.receive(entry.first, entry.second));
        assert(!consumer.receive(entry.first, entry.second));
    }
    bool invalid = false;
    try { createOrder(store, ""); }
    catch (const std::invalid_argument &) { invalid = true; }
    assert(invalid && store.orders.size() == 2 && store.outbox.size() == 2);
}
''')

    def test_projection_conflict_tombstone_and_recreation(self):
        self.verify("business_projection.cc", r'''
int main() {
    VersionedProjection projection;
    assert(projection.apply("a", 5, "", true));
    assert(!projection.apply("a", 4, "old", false));
    assert(!projection.apply("a", 5, "", true));
    bool conflict = false;
    try { projection.apply("a", 5, "revived", false); }
    catch (const std::invalid_argument &) { conflict = true; }
    assert(conflict);
    assert(projection.apply("a", 6, "fresh", false));
    assert(!projection.apply("a", 5, "", true));
    assert(projection.apply("b", 1, "independent", false));
}
''')

    def test_allocation_conservation_rounding_and_overflow(self):
        self.verify("business_allocation.cc", r'''
int main() {
    for (long long a = 0; a <= 4; ++a) {
        for (long long b = 0; b <= 4; ++b) {
            for (long long c = 0; c <= 4; ++c) {
                std::vector<long long> weights{a, b, c};
                long long sum = a + b + c;
                if (sum == 0) { continue; }
                for (long long total = 0; total <= 30; ++total) {
                    auto last = allocateLast(total, weights);
                    auto fair = allocateRemainder(total, weights);
                    assert(std::accumulate(last.begin(), last.end(), 0LL) == total);
                    assert(std::accumulate(fair.begin(), fair.end(), 0LL) == total);
                    for (size_t i = 0; i < weights.size(); ++i) {
                        assert(last[i] >= 0 && fair[i] >= 0);
                        long long floor = total * weights[i] / sum;
                        assert(fair[i] == floor || fair[i] == floor + 1);
                        if (weights[i] == 0) { assert(last[i] == 0 && fair[i] == 0); }
                    }
                }
            }
        }
    }
    assert((allocateRemainder(1, {1, 1, 1}) == std::vector<long long>{1, 0, 0}));
    assert(allocateRemainder(0, {}).empty());
    assert((allocateLast(0, {0, 0}) == std::vector<long long>{0, 0}));
    for (auto allocate : {allocateLast, allocateRemainder}) {
        bool invalid = false;
        try { allocate(1, {0, 0}); }
        catch (const std::invalid_argument &) { invalid = true; }
        assert(invalid);
        bool overflow = false;
        try { allocate(LLONG_MAX, {2}); }
        catch (const std::overflow_error &) { overflow = true; }
        assert(overflow);
    }
}
''')


if __name__ == "__main__":
    unittest.main()
