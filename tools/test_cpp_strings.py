import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from document_code import example_source

COMMON = r"""
#include <cassert>
#include <sstream>
#include <string>
#include <type_traits>
#include <utility>
void expect(const CString &value, const char *expected) {
    assert(std::string(value.cStr()) == expected);
    std::ostringstream output;
    output << value;
    assert(output.str() == expected);
}
int main() {
    CString empty, nullValue(nullptr), literalEmpty("");
    expect(empty, "");
    expect(nullValue, "");
    expect(literalEmpty, "");
    CString emptyCopy(empty);
    expect(emptyCopy, "");
    CString source("abc"), copied(source);
    assert(source.cStr() != copied.cStr());
    source += CString("d");
    expect(copied, "abc");
    expect(source, "abcd");
    CString assigned("old");
    assert(&(assigned = copied) == &assigned);
    copied += CString("!");
    expect(assigned, "abc");
    CString &alias = assigned;
    assigned = alias;
    expect(assigned, "abc");
    assigned = empty;
    expect(assigned, "");
    assigned = assigned;
    expect(assigned, "");
    assert(&(assigned += source) == &assigned);
    expect(assigned, "abcd");
    assigned += empty;
    expect(assigned, "abcd");
    assigned += assigned;
    expect(assigned, "abcdabcd");
    expect(empty + empty, "");
    expect(empty + source, "abcd");
    expect(source + empty, "abcd");
    expect(source + source, "abcdabcd");
    (empty += CString("a")) += CString("b");
    expect(empty, "ab");
    for (int i = 0; i < 100; ++i) {
        CString temporary(source);
        temporary = nullValue;
        temporary += source;
        expect(temporary, "abcd");
    }
    EXTRA
}
"""

MOVES = r"""
    static_assert(std::is_nothrow_move_constructible<CString>::value);
    static_assert(std::is_nothrow_move_assignable<CString>::value);
    CString original("owned");
    const char *buffer = original.cStr();
    CString moved(std::move(original));
    assert(moved.cStr() == buffer);
    expect(original, "");
    expect(moved, "owned");
    CString copyOfMovedFrom(original);
    expect(copyOfMovedFrom, "");
    CString assignedFromMovedFrom("old");
    assignedFromMovedFrom = original;
    expect(assignedFromMovedFrom, "");
    expect(original + moved, "owned");
    expect(moved + original, "owned");
    original += CString("reused");
    expect(original, "reused");
    CString target("replace");
    assert(&(target = std::move(moved)) == &target);
    assert(target.cStr() == buffer);
    expect(moved, "");
    CString &targetAlias = target;
    target = std::move(targetAlias);
    expect(target, "owned");
    CString movedEmpty(std::move(moved));
    expect(movedEmpty, "");
    target = std::move(movedEmpty);
    expect(target, "");
    moved = CString("again");
    expect(moved, "again");
"""


class CppStringBehaviorTest(unittest.TestCase):
    def test_string_examples(self):
        for filename in ("string_raii.cc", "string_raii_copy_move.cc"):
            with self.subTest(filename=filename):
                code = example_source(filename)
                driver = (
                    "#define CSTRING_NO_MAIN\n" + code
                    + COMMON.replace("EXTRA", MOVES if "copy_move" in filename else "")
                )
                with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parents[1] / ".agents") as directory:
                    path = Path(directory)
                    source = path / filename
                    source.write_text(code)
                    (path / "driver.cc").write_text(driver)
                    compiler = os.environ.get("CXX", "c++")
                    flags = ["-std=c++17", "-Wall", "-Wextra", "-Wpedantic"]
                    if os.environ.get("CSTRING_SANITIZE") == "1":
                        flags += [
                            "-fsanitize=" + os.environ.get("CSTRING_SANITIZERS", "address,undefined"),
                            "-fno-omit-frame-pointer", "-fno-sanitize-recover=all",
                        ]
                    for inputPath, binary, expected in (
                        (path / "driver.cc", path / "test", ""),
                        (source, path / "demo",
                         "abc\nreused\n" if "copy_move" in filename else "abcabcabc\nabcabc\n"),
                    ):
                        compiled = subprocess.run(
                            [compiler, *flags, str(inputPath), "-o", str(binary)],
                            capture_output=True, text=True, timeout=60,
                        )
                        self.assertEqual(compiled.returncode, 0, compiled.stderr)
                        executed = subprocess.run(
                            [str(binary)], capture_output=True, text=True, timeout=10,
                        )
                        self.assertEqual(executed.returncode, 0, executed.stderr)
                        self.assertEqual(executed.stderr, "")
                        self.assertEqual(executed.stdout, expected)


if __name__ == "__main__":
    unittest.main()
