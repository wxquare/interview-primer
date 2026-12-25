# interview-primer

面向软件工程师的面试学习指南，涵盖算法、数据结构、后端基础与系统设计。算法题解以 C++ 为主，配有专题模板和工程代码练习。

**[动手练习：LRU 缓存](algorithms/02-数据结构.md#lru-缓存面试练习)**（30 分钟）：手写 `get` / `put`，用容量为 2 的例子验证淘汰顺序，再口述并发访问与 TTL 过期处理两个追问。

## 学习入口

| 方向 | 内容 |
| --- | --- |
| **[算法面试](algorithms/README.md)** | LeetCode、剑指 Offer、高频题单、算法模板与代码实现 |
| **[系统设计面试](system-design/README.md)** | 后端基础、通用与电商系统设计、AI/Agent 工程面试 |

- **准备算法面试** — 从 [Top 100](algorithms/LeetCode-Top100.md) 开始，遇到薄弱点查[专题模板](docs/indexes/专题模板索引.md)；需要系统安排时参考[学习路线](docs/roadmap/00-学习路线.md)。
- **准备系统设计面试** — 先复习[后端基础](system-design/01-后端基础.md)，再练习[通用系统设计](system-design/02-通用系统设计.md)，说明需求、方案、取舍与故障处理。

完成练习后，按[复习方法](docs/复习方法.md)回顾薄弱点。查找具体题目可用[完整题单索引](docs/indexes/LeetCode源码索引.md)。

## 运行代码

题解源码集中在 `src/leetcode/` 和 `src/sword-offer/`，通用练习代码直接收录于算法专题文档。
可将需要的代码块保存到 `.agents/` 后运行；也可直接运行从文档提取代码的测试：

```bash
python3 -B -m unittest discover -s tools -p 'test_cpp_templates.py'
```

更多示例见[手撕代码与算法实现](docs/indexes/专题模板索引.md)，测试命令与覆盖范围见[示例验证说明](docs/示例验证.md)。

## 参与贡献

欢迎修正题解、补充面试题和改进说明，提交前请阅读[贡献指南](docs/贡献指南.md)。
