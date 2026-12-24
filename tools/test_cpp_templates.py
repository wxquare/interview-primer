import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

from document_code import code_examples, example_source


ROOT = Path(__file__).resolve().parents[1]
FAILING_TEMPLATES = (
    "c_string_operations.cc",
    "integer_conversion.cc",
)


def compile_and_run(source: str, *, run: bool = True) -> subprocess.CompletedProcess[str]:
    """Compile a C++ driver containing source and optionally execute it."""
    compiler = os.environ.get("CXX", "c++")
    with tempfile.TemporaryDirectory() as directory:
        temporary = Path(directory)
        driver = temporary / "driver.cc"
        binary = temporary / "driver"
        driver.write_text(source, encoding="utf-8")
        command = [
            compiler,
            "-std=c++17",
            "-Wall",
            "-Wextra",
            "-Wpedantic",
            str(driver),
            "-o",
            str(binary),
        ]
        compiled = subprocess.run(command, capture_output=True, text=True, check=False)
        if compiled.returncode != 0:
            raise AssertionError(
                f"C++ compilation failed\ncommand: {' '.join(command)}\n"
                f"stdout:\n{compiled.stdout}\nstderr:\n{compiled.stderr}"
            )
        if not run:
            return compiled
        executed = subprocess.run(
            [str(binary)], capture_output=True, text=True, check=False
        )
        if executed.returncode != 0:
            raise AssertionError(
                f"C++ driver failed with exit code {executed.returncode}\n"
                f"stdout:\n{executed.stdout}\nstderr:\n{executed.stderr}"
            )
        return executed


def include_driver(
    relative_path: str, assertions: str = ""
) -> str:
    """Return a driver extracted from an authoritative Markdown example."""
    if relative_path in code_examples():
        return example_source(relative_path, expand_includes=True) + "\n" + assertions
    migrated = {'coordinate_compression.cc': '### 9.1 坐标离散化', 'interview_valid_sudoku.cc': '### 9.2 数独合法性', 'linear_basis.cc': '### 9.3 异或线性基', 'manacher.cc': '### 9.4 Manacher 最长回文', 'z_function.cc': '### 9.5 Z 函数', 'matrix_exponentiation.cc': '### 9.6 矩阵快速幂', 'sorting_algorithms_collection.cc': '### 9.7 排序变体合集'}
    if relative_path in migrated:
        document = (ROOT / "algorithms/01-基础算法.md").read_text()
        section = document.split(migrated[relative_path], 1)[1]
        code = re.search(r"```cpp\n(.*?)```", section, re.S).group(1)
        return "#include <algorithm>\n#include <array>\n#include <cmath>\n#include <limits>\n#include <stdexcept>\n#include <vector>\nusing namespace std;\n" + code + "\n" + assertions
    if relative_path == "digit-dp-document":
        document = (ROOT / "algorithms/05-动态规划.md").read_text()
        section = document.split("### 10.1 字符串区间内的步进数", 1)[1]
        code = re.search(r"```cpp\n(.*?)```", section, re.S).group(1)
        return code + "\n" + assertions
    if relative_path == "graph-document":
        document = (ROOT / "algorithms/06-图论.md").read_text()
        code = "\n".join(re.findall(r"```cpp\n(.*?)```", document, re.S))
        headers = "algorithm array cmath deque functional limits numeric optional queue stack stdexcept string tuple unordered_map utility vector"
        prefix = "".join(f"#include <{header}>\n" for header in headers.split())
        return prefix + "using namespace std; constexpr long long INF = 1LL << 60;\n" + code + assertions
    raise ValueError(f"Unknown document example: {relative_path}")


class CppTemplateBehaviorTest(unittest.TestCase):
    def test_c_string_operations(self):
        compile_and_run(include_driver("c_string_operations.cc", r"""
#include <cassert>
int main() {
    char text[16] = "abcdef";
    cstringOps::move(text + 2, text, 4);
    assert(cstringOps::compare(text, "ababcd") == 0);
    char destination[16] = {};
    cstringOps::copyString(destination, "hello");
    cstringOps::concatenate(destination, "!");
    assert(cstringOps::length(destination) == 6);
    assert(cstringOps::compare(destination, "hello!") == 0);
}
"""))

    def test_integer_conversion(self):
        compile_and_run(include_driver("integer_conversion.cc", r"""
#include <cassert>
#include <limits>
int main() {
    int value = 0;
    assert(integerConversion::parse(" -2147483648 ", value));
    assert(value == std::numeric_limits<int>::min());
    assert(!integerConversion::parse("12x", value));
    assert(!integerConversion::parse("2147483648", value));
    assert(integerConversion::format(-255, 16) == "-ff");
    assert(integerConversion::format(10, 2) == "1010");
}
"""))

    def test_valid_sudoku(self):
        compile_and_run(include_driver("interview_valid_sudoku.cc", r"""
#include <cassert>
int main() {
    std::vector<std::vector<char>> board(9, std::vector<char>(9, '.'));
    board[0][0] = '5'; board[1][1] = '3'; board[4][4] = '7';
    assert(validSudoku(board));
    board[0][1] = '5';
    assert(!validSudoku(board));
}
"""))

    def test_sorting_algorithms(self):
        compile_and_run(include_driver("sorting_algorithms_collection.cc", r"""
#include <algorithm>
#include <cassert>
int main() {
    using Sort = void (*)(std::vector<int>&);
    const std::vector<Sort> sorts{
        sortingAlgorithms::bubbleSort,
        sortingAlgorithms::insertionSort,
        sortingAlgorithms::selectionSort,
        sortingAlgorithms::shellSort,
        sortingAlgorithms::quickSort,
        sortingAlgorithms::mergeSort,
        sortingAlgorithms::countingSort,
        sortingAlgorithms::radixSort,
        sortingAlgorithms::bucketSort,
        sortingAlgorithms::heapSort,
    };
    for (Sort sort : sorts) {
        std::vector<int> values{5, 1, 3, 3, -2, 8, 0};
        auto expected = values;
        std::sort(expected.begin(), expected.end());
        sort(values);
        assert(values == expected);
        std::vector<int> empty;
        sort(empty);
        assert(empty.empty());
    }
}
"""))

    def test_migrated_document_templates(self):
        templates = ROOT / "algorithms"
        data = (templates / "02-数据结构.md").read_text()
        dynamic = (templates / "05-动态规划.md").read_text()
        def code(document, marker):
            section = document.split(marker, 1)[1]
            return re.search(r"```cpp\n(.*?)```", section, re.S).group(1)
        source = "#include <algorithm>\n#include <cassert>\n#include <limits>\n#include <memory>\n#include <numeric>\n#include <optional>\n#include <stdexcept>\n#include <vector>\nusing namespace std;\n"
        source += code(data, "### 11.9 动态开点")
        source += code(data, "### 11.10 主席树")
        source += code(dynamic, "### 9.1 旅行商")
        section = dynamic.split("### 12.1 值域前缀最大值", 1)[1]
        source += "\n".join(re.findall(r"```cpp\n(.*?)```", section.split("### 12.2", 1)[0], re.S))
        source += r"""
int main() {
    DynamicRangeSum tree(0, 7);
    vector<int> values(8);
    for (int step = 0; step < 50; ++step) {
        int left = step % 8, right = (step * 3) % 8;
        if (left > right) swap(left, right);
        int value = step % 7 - 3;
        tree.assign(left, right, value);
        fill(values.begin() + left, values.begin() + right + 1, value);
        for (int a = 0; a < 8; ++a)
            for (int b = a; b < 8; ++b)
                assert(tree.query(a, b) == accumulate(values.begin() + a, values.begin() + b + 1, 0LL));
    }
    assert(tree.query(2, 1) == 0);
    PersistentSegmentTree pst(4);
    vector<int> input{2, 1, 2, 0, 3};
    for (int value : input) pst.append(value);
    for (int a = 0; a < 5; ++a)
        for (int b = a + 1; b <= 5; ++b) {
            vector<int> expected(input.begin() + a, input.begin() + b);
            sort(expected.begin(), expected.end());
            for (int k = 1; k <= b - a; ++k)
                assert(pst.kth(a, b, k) == expected[k - 1]);
        }
    assert(travelingSalesman({{0, 10, 15, 20}, {10, 0, 35, 25},
                             {15, 35, 0, 30}, {20, 25, 30, 0}}) == 80);
    assert(travelingSalesman({{0, 1}, {-1, 0}}) == -1);
    assert(travelingSalesman({}) == 0);
    assert(lengthOfLIS({}) == 0);
    assert(lengthOfLIS({-2, -2, 0, 1000000000, 1}) == 3);
}
"""
        compile_and_run(source)

    def test_digit_dp(self):
        compile_and_run(include_driver("digit-dp-document", r"""
#include <cassert>
int main() {
    assert(digitDp::countSteppingNumbers("0", "21") == 13);
    assert(digitDp::countSteppingNumbers("10", "15") == 2);
    assert(digitDp::countSteppingNumbers("11", "11") == 0);
}
"""))

    def test_migrated_graph_templates(self):
        compile_and_run(include_driver("graph-document", r"""
#include <cassert>
int main() {
    assert(solvePuzzle("123456780") == 0);
    assert(solvePuzzle("123456708") == 1);
    assert(solvePuzzle("123456870") == -1);
    assert(solvePuzzle("123456780", "123456708") == 1);
    assert(shortestPathLength({{1,2,3}, {0}, {0}, {0}}) == 4);
    assert(shortestPathLength({{1}, {0}, {}}) == -1);
    assert(shortestPathLength({}) == 0);
    auto components = stronglyConnectedComponents({{1}, {0,2}, {3}, {2}, {}});
    for (auto& part : components) sort(part.begin(), part.end());
    sort(components.begin(), components.end());
    assert((components == vector<vector<int>>{{0,1}, {2,3}, {4}}));
    assert(stronglyConnectedComponents({}).empty());
    assert(longestSimpleDirectedCycle({{1,2}, {0,2}, {0}}) == 3);
    assert(longestSimpleDirectedCycle({{1}, {2}, {}}) == -1);
    DSU uf(3);
    assert(uf.unite(0,1) && !uf.unite(0,1) && uf.components == 2);
    vector<vector<pair<int,int>>> graph{{{1,0}}, {{0,0},{2,1}}, {{1,1}}};
    assert(findBridges(graph).size() == 2);
    assert(cutVertices(graph) == vector<bool>({false,true,false}));
    vector<vector<pair<int,int>>> parallel{{{1,0},{1,1}}, {{0,0},{0,1}}};
    assert(findBridges(parallel).empty());
    HeavyLightDecomposition hld(5);
    for (auto [u,v] : vector<pair<int,int>>{{0,1},{0,2},{1,3},{1,4}})
        hld.addEdge(u,v);
    hld.build();
    auto segments = hld.pathSegments(3,2);
    vector<int> positions;
    for (auto [left,right] : segments)
        for (int i = left; i <= right; ++i) positions.push_back(i);
    vector<int> expected{hld.index(3),hld.index(1),hld.index(0),hld.index(2)};
    sort(positions.begin(),positions.end()); sort(expected.begin(),expected.end());
    assert(positions == expected);
    assert(sumOfDistancesInTree(3, {{1},{0,2},{1}}) == vector<long long>({3,2,3}));
    using namespace binaryTreeTraversal;
    Node a(1), b(2), c(3); a.left = &b; a.right = &c;
    assert(preOrder(&a) == vector<int>({1,2,3}));
    assert(inOrder(&a) == vector<int>({2,1,3}));
    assert(postOrder(&a) == vector<int>({2,3,1}));
    assert(postOrder(nullptr).empty());
    assert(zeroOneBfs(3, {{0,1,0},{1,2,1}}, 0)[2] == 1);
    assert(maxFlowExample() == 3);
    MinCostMaxFlow flow(4);
    flow.addEdge(0,1,1,0); flow.addEdge(0,2,1,0);
    flow.addEdge(1,3,1,-3); flow.addEdge(2,3,1,2);
    assert(flow.flow(0,3) == make_pair(2, -1LL));
    assert(flow.flow(0,3) == make_pair(0, 0LL));
    assert(flow.flow(0,0) == make_pair(0, 0LL));
}
"""))

    def test_graph_cycles(self):
        compile_and_run(include_driver("graph-document", r"""
#include <cassert>
int main() {
    assert(shortestCycle({{1,2}, {0,2}, {1,0,3}, {2}}) == 3);
    assert(shortestCycle({{1}, {0,2}, {1,3}, {2}}) == -1);
    assert(longestCycle({1, 2, 0, 2}) == 3);
    assert(longestCycle({1, 2, -1}) == -1);
}
"""))

    def test_dinic(self):
        compile_and_run(include_driver("graph-document", r"""
#include <cassert>
int main() {
    Dinic flow(4);
    flow.addEdge(0, 1, 2); flow.addEdge(0, 2, 3);
    flow.addEdge(1, 2, 1); flow.addEdge(1, 3, 1);
    flow.addEdge(2, 3, 2);
    assert(flow.maxFlow(0, 3) == 3);
    Dinic parallel(2);
    parallel.addEdge(0, 1, 2); parallel.addEdge(0, 1, 3);
    assert(parallel.maxFlow(0, 1) == 5);
}
"""))

    def test_lowest_common_ancestor(self):
        compile_and_run(include_driver("graph-document", r"""
#include <cassert>
int main() {
    TreeLCA lca({{1,2}, {0,3,4}, {0,5,6}, {1}, {1}, {2}, {2}}, 0);
    assert(lca.query(3, 4) == 1);
    assert(lca.query(3, 5) == 0);
    assert(lca.query(2, 6) == 2);
    assert(lca.query(0, 6) == 0);
}
"""))


if __name__ == "__main__":
    unittest.main()
