# 贡献指南

欢迎修正题解、补充面试题和改进学习说明。

## 修改哪些文件

| 内容 | 必要更新 |
| --- | --- |
| 新增 LeetCode 题解 | 源码、完整题单 README 和完整索引，补充关键思路与受影响的分类索引 |
| 仅收录原题 | 完整题单 README 和完整索引，链接原题，源码列标为待补，不建空文件 |
| 给已有题补源码 | 保留题号和分类，将索引中的原题或待补状态改为源码引用 |
| 其他算法、系统设计内容 | 修改对应文件和所属目录 README |
| 纠错、补来源、改排版 | 直接修改原文件及受影响引用 |

完整题单见 [LeetCode README](../algorithm-interview/leetcode/README.md)，
源码定位见[完整索引](../algorithm-interview/guides/indexes/leetcode-problems.md)。
保留现有题号，整理题单时同步核对数量。命名见[命名规范](naming-conventions.md)。

## 内容要求

- 题解说明核心思路、复杂度和边界情况，注明平台提供的接口或节点定义。
- 改变代码行为时补回归用例，说明运行命令与结果。
- 引用或改编第三方材料时附作者和原始链接，保留已有声明，确认相应使用条件。
- 当前尚未设置整体许可证，不能把已有第三方材料当作可统一重新授权的内容。
- 个人进度和错题记录保存在本地 .local/reviews/。

## 提交前检查

需要 Python 3.11+ 和支持 C++17 的编译器，在仓库根目录运行。

```bash
python3 tools/check_markdown_consistency.py
python3 -m unittest discover -s tools -p 'test_*.py'
```

整理题单时按 [AGENTS.md](../AGENTS.md) 保存基线并检查题号集合。
PR 简要说明改了什么、如何验证及引用来源。测试范围见[示例验证说明](example-verification.md)。
