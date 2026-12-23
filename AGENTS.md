# Agent Workspace Rules

## Scope

This file is the authoritative instruction entry point for agents working in
this repository. The `.agents/` directory is reserved for agent-only temporary
state, local configuration, isolated Git worktrees, SDD ledgers, review
packages, and migrated historical temporary artifacts. It must not contain
reviewable work products.

## Temporary Work Products

All agent-created temporary artifacts, local Git worktrees, ledgers, review
packages, and migrated historical temporary artifacts belong under `.agents/`.
Do not create new agent temporary content under `work/`, `docs/`, source
directories, or the repository root. `work/` is ignored by Git and is not a
reviewable work-product location.

## Worktree Location

All agent-created Git worktrees must be placed under `.agents/worktrees/`.
This directory is local-only and must remain ignored by Git. The
`.agents/worktrees/` exception does not change the temporary-artifact rule:
these worktrees are local-only and ignored by Git.

## Historical Temporary Artifacts

Migrated historical `docs/superpowers/` temporary artifacts belong under
`.agents/docs/superpowers/`. Do not create new agent temporary content under
`docs/` or any retired legacy path.

## Language Requirements

Repository-facing documentation should match the surrounding content language.
If no language is specified, use Chinese for reader-facing documentation and
English for technical execution details.

## File Conventions

- Use ISO dates in file names: `YYYY-MM-DD-topic-name.md`.
- Keep one document as the canonical source for each deliverable; link to it
  instead of creating copies.
- Use Markdown for text work products unless another format is explicitly
  required.

## C++ 面试代码命名与风格

以下规则适用于本项目新增或修改的 C++ 面试代码，包括独立源码和文档中的 C++ 示例。以简洁、直观、方便面试手写和逐步学习为目标；既有代码按实际修改范围逐步统一。

- 类、结构体、类型别名和模板类型参数使用大驼峰，如 `LRUCache`、`ThreadSafeLRU`、`Node`、`Key`、`Value`。常见缩写 `LRU`、`TTL` 保持全大写，组合类型名统一写作 `LRUCacheTTL`、`ThreadSafeLRUCacheTTL`。
- 函数和方法使用小驼峰，通常以动词开头，如 `get`、`put`、`removeExpired`、`nowSeconds`。
- 成员变量、参数和局部变量统一使用小驼峰，如 `cache`、`keyTable`、`capacity`、`ttlSeconds`。不使用下划线分词、成员变量尾部 `_` 或 `m_` 等前缀。
- 含义清楚时允许常见短名，如迭代器 `it`、容量 `cap`、互斥锁 `mu`；不要为简短牺牲可读性。时间等带单位的数值应在名称中体现单位，如 `ttlSeconds`。
- 独立练习 `.cc` 文件在头文件引用之后统一写 `using namespace std;`，正文直接使用 `list`、`unordered_map` 等标准库名称。可复用头文件不在全局导入命名空间，以免影响包含方。
- 优先直接使用标准容器，用 `auto` 简化迭代器声明；仅在确实有助于理解时引入类型别名、辅助函数或抽象层。
- `sort` 和 `priority_queue` 需要自定义比较规则时优先使用 lambda；C++17 优先队列用 `decltype` 指定比较器类型并传入比较器对象。默认排序或标准 `less`、`greater` 足够时可直接使用。
- 使用提前返回减少嵌套，保持控制流程直观。简化代码时仍须保留必要的边界处理和正确性约束。
- 同一题目的递进版本保持相同的核心字段命名、数据结构约定和操作顺序，每一步突出新增能力，并用简短中文注释说明。
- 中文注释重点解释问题约定、边界、复杂度和实现原因，避免逐行复述代码。工程扩展与测试不要淹没面试核心实现。
- 排版遵循仓库根目录的 `.clang-format`：4 空格缩进、100 字符行宽。命名规则需要人工保持，格式化工具不会自动重命名标识符。

## 学习专题文档分层

- `algorithm-interview/leetcode/README.md` 负责导航、粗粒度分类和完整题单；不在这里堆放完整推导、长表格或重复模板。
- `algorithm-interview/templates/*.md` 负责专题的系统学习：问题识别、核心思想、可复用 C++ 模板、复杂度、易错点和复习安排，不替代 README 的完整题单职责。
- 每个主要专题以 7 天为一个复习闭环：先建立模型，再覆盖模板和变体，最后进行混合练习、盲写和错题回收。子分类可以跨天安排，但不重复创建另一套周期。
- 一个专题只保留一个详细模板作为学习内容的权威来源；README 是完整题单的权威入口，索引文件通过链接引用，避免知识说明在多个文件中漂移。
- 题单整理时每行只放一个题目，并在题目右侧使用 `【关键点/解题思路】` 标识该题的主要考点或解法。
- 题单整理遵循保守原则：不得删除、遗漏或减少原有题目；允许补充题目、调整分类、拆分同一行中的多个题目和统一格式，但整理前后必须核对原有条目仍全部保留。
- 专题一级分类使用连续数字编号，二级分类使用 `1.1`、`1.2` 等数字编号；解释性文字、模板说明和复习表不强制添加 `【】`。
- README 与 templates 的职责调整不得导致 README 题号集合减少；题目移动或重新归类后，必须核对整理前后的题号集合和数量。

## 文档检查

- 普通检查：`python3 tools/check_markdown_consistency.py`。
- 检查脚本测试：`python3 -m unittest discover -s tools -p 'test_*.py'`。
- 需要保护题号集合时，先保存修改前的 `algorithm-interview/leetcode/README.md`，再运行：`python3 tools/check_markdown_consistency.py --baseline /path/to/README-before.md`。
- 检查脚本返回非零状态时，不得提交文档整理结果；修复题目行、标题编号、本地链接或 LeetCode 链接后再提交。
