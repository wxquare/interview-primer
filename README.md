# interview-primer

面向软件工程师的面试学习指南，涵盖算法、数据结构、后端基础与系统设计。算法题解以 C++ 为主，配有专题模板和工程代码练习。

**[动手练习：LRU 缓存](algorithm-interview/templates/2-数据结构.md#lru-缓存面试练习)**（30 分钟）：手写 `get` / `put`，用容量为 2 的例子验证淘汰顺序，再口述并发访问与 TTL 过期处理两个追问。

## 学习入口

| 方向 | 内容 |
| --- | --- |
| **[算法面试](algorithm-interview/README.md)** | LeetCode、剑指 Offer、高频题单、算法模板与代码实现 |
| **[系统设计面试](system-design-interview/README.md)** | 后端基础、通用与电商系统设计、AI/Agent 工程面试 |

- **准备算法面试** — 从 [Top 100](algorithm-interview/leetcode/top100.md) 开始，遇到薄弱点查[专题模板](algorithm-interview/templates/README.md)；需要系统安排时参考[学习路线](algorithm-interview/guides/roadmap/00-start-here.md)。
- **准备系统设计面试** — 先复习[后端基础](system-design-interview/question-bank/backend-1000-foundations.md)，再练习[通用系统设计](system-design-interview/question-bank/system-design-general-100.md)，说明需求、方案、取舍与故障处理。

完成练习后，按[复习方法](guides/review-method.md)回顾薄弱点。查找具体题目可用[完整题单索引](algorithm-interview/guides/indexes/leetcode-problems.md)。

## 运行代码

源码按题目或专题独立组织，部分题目需要评测平台提供接口。下面以 KMP 示例为例，需要支持 C++17 的编译器。

```bash
git clone https://github.com/wxquare/interview-primer.git
cd interview-primer
g++ -std=c++17 -O2 algorithm-interview/implementations/src/string_kmp.cc -o /tmp/string_kmp
/tmp/string_kmp
```

更多示例见[手撕代码与算法实现](algorithm-interview/implementations/README.md)，测试命令与覆盖范围见[示例验证说明](guides/example-verification.md)。

## 参与贡献

欢迎修正题解、补充面试题和改进说明，提交前请阅读[贡献指南](guides/contribution-guide.md)。
