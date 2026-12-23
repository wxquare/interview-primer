# 示例验证说明

测试需要 Python 3.11+ 和支持 C++17 的编译器，不依赖第三方 Python 包。

```bash
python3 tools/check_markdown_consistency.py
python3 -m unittest discover -s tools -p 'test_*.py'
```

## 已覆盖的示例

测试直接包含仓库源码。模板测试位于
[test_cpp_templates.py](../tools/test_cpp_templates.py)，字符串测试位于
[test_cpp_strings.py](../tools/test_cpp_strings.py)。

| 示例（implementations/src） | 验证内容 |
| --- | --- |
| c_string_operations.cc | 重叠移动、复制、拼接、比较与长度 |
| integer_conversion.cc | 整数边界、非法输入与进制输出 |
| interview_valid_sudoku.cc | 有效棋盘与重复数字 |
| sorting_algorithms_collection.cc | 十种排序及空数组 |
| math_combinations.cc | 组合数、越界参数与模运算样例 |
| math_practice_snippets.cc | 素数、筛法、最大公约数、最小公倍数与幂 |
| number_theory_algorithms.cc | 素数、因数、扩展欧几里得、模幂与组合数 |
| digit_dp.cc | 步进数区间与边界样例 |
| graph_functional_graph_cycles.cc | 有向与无向图的有环、无环样例 |
| graph_max_flow_dinic.cc | 最大流与平行边 |
| tree_lowest_common_ancestor.cc | 同子树、跨子树与祖先查询 |
| string_raii.cc | 空值、深拷贝、自赋值、自拼接与示例输出 |
| string_raii_copy_move.cc | 基础字符串行为、移动所有权与源对象复用 |

这 13 个示例有行为测试，不代表整个仓库已验证。
其他源码及 LeetCode 平台题需按各自运行条件检查。

## CI

[GitHub Actions](../.github/workflows/ci.yml) 在 push、PR 和手动运行时执行文档检查及全部测试，
并在 Linux 下单独运行字符串 ASan/UBSan。本机内存检查方式见[字符串示例说明](../algorithm-interview/implementations/README.md)。
