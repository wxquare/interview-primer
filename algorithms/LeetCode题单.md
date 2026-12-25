# LeetCode 题单

## 导航

- [学习路线入口](../docs/roadmap/00-学习路线.md)
- [完整 LeetCode 题单](../docs/indexes/LeetCode源码索引.md)
- [按主题索引](../docs/indexes/按主题索引.md)
- [按模式索引](../docs/indexes/按模式索引.md)
- [按难度索引](../docs/indexes/按难度索引.md)
- [按来源索引](../docs/indexes/按来源索引.md)
- 当前面试全量题单共收录 574 道去重题目；LeetCode 题目分配在前六类，第 7 类为“智力与逻辑”，第 8 类为“并发与同步”；两类另含本地面试扩展。
- 本文按专题组织完整题单；源码位于 `../src/leetcode/`，按主要解法归入六个主题目录，模拟题位于“基础算法”的二级目录中。

## 1. 基础算法

按八类方法维护完整题单与不同解法记录，与[基础算法手册](01-基础算法.md)同名同序。模板、适用条件、证明与递进练习集中在手册。

### 1. 双指针

模板见[基础算法手册第 1 节](01-基础算法.md#1-双指针)。

> 识别信号：两个或多个下标协作移动，以排除不可能的答案、原地处理元素，或标记连续段的边界。

#### 1.1 对撞双指针

- [15. 三数之和](https://leetcode.cn/problems/3sum)【排序 + 双指针；枚举第一个数后，对撞寻找其余两数并去重】
- [125. 验证回文串](https://leetcode.cn/problems/valid-palindrome)【首尾夹逼；跳过非字母数字字符后比较】
- [167. 两数之和 II - 输入有序数组](https://leetcode.cn/problems/two-sum-ii-input-array-is-sorted)【双指针夹逼；利用有序性按和的大小收缩搜索空间】

#### 1.2 同向指针

- [26. 删除有序数组中的重复项](https://leetcode.cn/problems/remove-duplicates-from-sorted-array)【同向快慢指针；读指针扫描，写指针维护去重结果的尾部】
- [151. 反转字符串中的单词](https://leetcode.cn/problems/reverse-words-in-a-string)【双指针 + 局部翻转；原地整理单词边界后逐段翻转】
- [283. 移动零](https://leetcode.cn/problems/move-zeroes)【同向快慢指针；读指针扫描非零元素，写指针维护写入位置】
- [392. 判断子序列](https://leetcode.cn/problems/is-subsequence)【同向双指针；依次匹配 `s` 与 `t`，进阶可预处理 `t` 的序列自动机】
- [2938. 区分黑球与白球](https://leetcode.cn/problems/separate-black-and-white-balls)【同向扫描；遇到白球时累计左侧黑球数量，即需要跨过的黑球数】

#### 1.3 快慢指针：循环检测

- [141. 环形链表](https://leetcode.cn/problems/linked-list-cycle)【Floyd 判环；快指针每次两步、慢指针每次一步，相遇即存在循环】
- [142. 环形链表 II](https://leetcode.cn/problems/linked-list-cycle-ii)【Floyd 找环入口；相遇后将一指针移回起点，两指针同步前进再次相遇于入口】
- [202. 快乐数](https://leetcode.cn/problems/happy-number)【状态映射 + Floyd 判环；反复替换为各位平方和，最终到达 1 或进入循环】
- [287. 寻找重复数](https://leetcode.cn/problems/find-the-duplicate-number)【数组映射成链表 + Floyd 找环；不修改原数组，在 $O(n)$ 时间和 $O(1)$ 空间内找到重复数】

#### 1.4 分组双指针

- [228. 汇总区间](https://leetcode.cn/problems/summary-ranges)【分组扫描；用起止下标识别 `nums[j + 1] != nums[j] + 1` 的断点】
- [2970. 统计移除递增子数组的数目 I](https://leetcode.cn/problems/count-the-number-of-incremovable-subarrays-i)【前后缀 + 双指针；枚举删除区间的左右边界】

#### 1.5 三指针分区

- [75. 颜色分类](https://leetcode.cn/problems/sort-colors)【荷兰国旗；`left`、`cur`、`right` 分别维护 0 区、未知区和 2 区】


- [16. 最接近的三数之和](https://leetcode.cn/problems/3sum-closest)【排序 + 双指针维护最小差值】

- [18. 四数之和](https://leetcode.cn/problems/4sum)【排序 + 两层枚举 + 双指针去重】

- [27. 移除元素](https://leetcode.cn/problems/remove-element)【读写指针压缩合法元素】

- [80. 删除有序数组中的重复项 II](https://leetcode.cn/problems/remove-duplicates-from-sorted-array-ii)【同向双指针；写入位置最多保留每个值两次】

- [88. 合并两个有序数组](https://leetcode.cn/problems/merge-sorted-array)【从后向前双指针写入】

### 2. 滑动窗口

模板见[基础算法手册第 2 节](01-基础算法.md#2-滑动窗口)。

> 识别信号：处理连续子串或子数组；`right` 扩张窗口，`left` 在窗口不合法或已满足条件时收缩。哈希表、计数数组和单调队列是维护窗口状态的工具。

- [1423. 可获得的最大点数](https://leetcode.cn/problems/maximum-points-you-can-obtain-from-cards)【前缀和/滑动窗口；枚举从两端取得的牌数】

- [2747. 统计没有收到请求的服务器数目](https://leetcode.cn/problems/count-zero-request-servers)【离线排序 + 滑动窗口；按查询时间维护活跃服务器】

#### 2.1 固定长度窗口

- [219. 存在重复元素 II](https://leetcode.cn/problems/contains-duplicate-ii)【固定窗口 Hash Set；窗口宽度不超过 `k`】
- [239. 滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum)【固定窗口 + 单调队列；队首始终是窗口最大值候选】
- [438. 找到字符串中所有字母异位词](https://leetcode.cn/problems/find-all-anagrams-in-a-string)【固定窗口 + 字符频次；窗口长度等于模式串长度】
- [567. 字符串的排列](https://leetcode.cn/problems/permutation-in-string)【固定窗口 + 频次匹配；判断是否存在排列子串】
- [1052. 爱生气的书店老板](https://leetcode.cn/problems/grumpy-bookstore-owner)【固定窗口求和；选择连续 `minutes` 分钟挽回最多顾客】

#### 2.2 可变窗口：最长与计数

- [3. 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters)【不定长窗口；用索引 Map 或计数数组维护无重复约束】
- [30. 串联所有单词的子串](https://leetcode.cn/problems/substring-with-concatenation-of-all-words)【按单词长度分组的窗口 + 词频统计】
- [2024. 考试的最大困扰度](https://leetcode.cn/problems/maximize-the-confusion-of-an-exam)【不定长窗口；窗口内较少字符数不超过 `k`】
- [1004. 最大连续 1 的个数 III](https://leetcode.cn/problems/max-consecutive-ones-iii)【不定长窗口；窗口内 0 的数量不超过 `k`】
- [424. 替换后的最长重复字符](../src/leetcode/基础算法/模拟/424_character_replacement.cc)【滑动窗口；维护窗口最大频次并限制替换次数】
- [2962. 统计最大元素出现至少 K 次的子数组](https://leetcode.cn/problems/count-subarrays-where-max-element-appears-at-least-k-times)【满足条件后收缩左边界；累计以当前右端点结尾的合法子数组】
- [3298. 统计重新排列后包含另一个字符串的子字符串数目 II](https://leetcode.cn/problems/count-substrings-that-can-be-rearranged-to-contain-a-string-ii)【需求频次窗口；满足覆盖后累计合法左边界数量】
- [3134. 找出唯一性数组的中位数](../src/leetcode/搜索/3134_median_of_uniqueness_array.cc)【二分答案 + 滑动窗口；统计不同元素数量不超过阈值的子数组】

#### 2.3 可变窗口：最短覆盖

- [76. 最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring)【需求计数 + 窗口计数；覆盖目标后极致收缩左边界】
- [209. 长度最小的子数组](https://leetcode.cn/problems/minimum-size-subarray-sum)【正数数组窗口和；和满足目标后收缩】
- [862. 和至少为 K 的最短子数组](https://leetcode.cn/problems/shortest-subarray-with-sum-at-least-k)【前缀和 + 单调队列；用于包含负数的最短区间和】

#### 2.4 窗口中的有序查询

- [220. 存在重复元素 III](https://leetcode.cn/problems/contains-duplicate-iii)【窗口 + 有序集合 `lower_bound`；同时约束下标距离与数值距离】


- [992. K 个不同整数的子数组](https://leetcode.cn/problems/subarrays-with-k-different-integers)【至多 K 种减至多 K-1 种】

### 3. 哈希与前缀状态

模板见[基础算法手册第 3 节](01-基础算法.md#3-哈希与前缀状态)。

> 识别信号：核心是快速查询历史状态、统计频次、验证映射关系或将等价对象分组；题目本身不以连续窗口为主要结构。

- [238. 除了自身以外数组的乘积](https://leetcode.cn/problems/product-of-array-except-self)【前缀积 + 后缀积；两次扫描避免使用除法】

#### 3.1 在线查找与集合去重

- [1. 两数之和](https://leetcode.cn/problems/two-sum)【在线 Hash Map；一边查补数，一边存当前数】
- [128. 最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence)【Hash Set + 智能起点；仅从 `x - 1` 不存在的位置开始扩展】
- [202. 快乐数](https://leetcode.cn/problems/happy-number)【Hash Set 记录历史状态以检测循环；也可作为快慢指针题复习】
- [217. 存在重复元素](https://leetcode.cn/problems/contains-duplicate)【Hash Set；插入时检查元素是否已出现】

#### 3.2 字符频次与奇偶性

- [242. 有效的字母异位词](https://leetcode.cn/problems/valid-anagram)【频次数组对比；先加后减并可在负数时提前退出】
- [266. 回文排列](https://leetcode.cn/problems/palindrome-permutation)【奇偶计数；最多一个字符可出现奇数次】
- [383. 赎金信](https://leetcode.cn/problems/ransom-note)【字符频次余额；可用 `int[26]` 实现】
- [387. 字符串中的第一个唯一字符](https://leetcode.cn/problems/first-unique-character-in-a-string)【先统计频次，再按原顺序查找频次为 1 的字符】
- [409. 最长回文串](https://leetcode.cn/problems/longest-palindrome)【统计成对字符；该题的贪心证明保留在贪心题单】

#### 3.3 映射、归类与前缀状态

- [49. 字母异位词分组](https://leetcode.cn/problems/group-anagrams)【等类规约；排序字符串或字符频次作为 Map 的 Key】
- [205. 同构字符串](https://leetcode.cn/problems/isomorphic-strings)【双向映射；验证两个字符集合的一一对应】
- [290. 单词规律](https://leetcode.cn/problems/word-pattern)【双向 Hash；字符与单词构成双射】
- [560. 和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k)【前缀和 + 频次 Map；查找之前出现过的 `prefix - k`】



- [454. 四数相加 II](https://leetcode.cn/problems/4sum-ii)【两两配对和 + 哈希表】

- [974. 和可被 K 整除的子数组](https://leetcode.cn/problems/subarray-sums-divisible-by-k)【前缀余数规范化与频次】

- [1915. 最美子字符串的数目](https://leetcode.cn/problems/number-of-wonderful-substrings)【状态压缩 + 前缀异或；枚举零或一个奇数频次的掩码差异】

### 4. 排序、Top K 与选择

模板见[基础算法手册第 4 节](01-基础算法.md#4-排序top-k-与选择)。

- [面试题 17.09. 第 k 个数](https://leetcode.cn/problems/get-kth-magic-number-lcci)【三指针或优先队列；按丑数生成顺序求第 k 个数】
- [179. 最大数](https://leetcode.cn/problems/largest-number)【自定义逆序排序 + 贪心】
- [912. 排序数组，快速排序和归并排序](https://leetcode.cn/problems/sort-an-array)【三段式快速排序less,more】
> 知识点：数组插入排序【原地、稳定；将当前元素插入左侧已排序区，适合近乎有序的数据】
- [147. 对链表进行插入排序](https://leetcode.cn/problems/insertion-sort-list)【插入排序；维护已排序链表，将当前节点插入正确位置】
- [148. 链表归并排序](https://leetcode.cn/problems/sort-list)【归并排序；快慢指针拆分链表，再合并两个有序链表】
- [1329. 将矩阵按对角线排序](https://leetcode.cn/problems/sort-the-matrix-diagonally)【按对角线分组；分别排序后写回矩阵】
- [2512. 奖励最顶尖的 K 名学生](https://leetcode.cn/problems/reward-top-k-students)【评分统计 + 排序/堆；按总分降序、学生编号升序取前 K 名】
- [215. 数组中的第 K 个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array)【快速选择/最小堆；平均 $O(n)$ 定位第 K 大元素】
- [347. 前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements)【频次统计 + 堆或桶排序；提取高频元素】
- [295. 数据流的中位数](https://leetcode.cn/problems/find-median-from-data-stream)【对顶堆；最大堆维护较小一半、最小堆维护较大一半，堆顶给出中位数】
- [703. 数据流中的第 K 大元素](https://leetcode.cn/problems/kth-largest-element-in-a-stream)【大小为 K 的最小堆；流式插入后堆顶始终是第 K 大元素】


- [215. 数组中的第 K 个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array)【排序后决策；排序后直接定位，或维护大小为 K 的最小堆保留当前 K 个最大元素】

- [692. 前 K 个高频单词](https://leetcode.cn/problems/top-k-frequent-words)【同频按字典序】

- [973. 最接近原点的 K 个点](https://leetcode.cn/problems/k-closest-points-to-origin)【排序或选择，平方距离使用足够宽类型】

### 5. 枚举与贡献统计

模板见[基础算法手册第 5 节](01-基础算法.md#5-枚举与贡献统计)。

- [2555. 两个线段获得的最多奖品](https://leetcode.cn/problems/maximize-win-from-two-segments)【维护左边，枚举右边】
- [2735. 收集巧克力](https://leetcode.cn/problems/collecting-chocolates)【枚举旋转次数；维护每种巧克力当前可取得的最低价格】
- [3404. 统计特殊子序列的数目](https://leetcode.cn/problems/count-special-subsequences)【枚举中间结构；结合数值关系和频次统计方案】


- [2171. 拿出最少数目的魔法豆](https://leetcode.cn/problems/removing-minimum-number-of-magic-beans)【枚举保留值；清空较小袋、削减较大袋，全程只移除豆子】

- [2731. 移动机器人](https://leetcode.cn/problems/movement-of-robots)【相撞等价于穿透，转化为排序后的距离贡献】

- [2824. 统计和小于目标的下标对数目](https://leetcode.cn/problems/count-pairs-whose-sum-is-less-than-target)【排序 + 双指针计数】

### 6. 模拟、分组与事件扫描

模板见[基础算法手册第 6 节](01-基础算法.md#6-模拟分组与事件扫描)。

- [6. Z 字形变换](../src/leetcode/基础算法/6_zig_zag_conversion.cc)【字符串分行模拟；按行号往返移动并拼接结果】
- [8. 字符串转换整数（atoi）](https://leetcode.cn/problems/string-to-integer-atoi)【字符串解析；处理前导空格、符号、非法字符与整数溢出】
- [66. 加一](https://leetcode.cn/problems/plus-one)【模拟进位；从最低位向前传播进位】
- [65. 有效数字](https://leetcode.cn/problems/valid-number)【一个字符串包含+-.e判断是否是一个有效的数字】
- [415. 字符串相加](https://leetcode.cn/problems/add-strings)【逐位模拟加法；从低位向高位维护进位】
- [556. 下一个更大元素 III](../src/leetcode/搜索/556_next_greater_element_iii.cc)【下一个排列；交换、反转后缀并检查整数范围】
- [466. 统计重复个数](https://leetcode.cn/problems/count-the-repetitions)【循环模拟 + 周期加速；记录重复状态避免逐字符超时】
- [1103. 分糖果 II](https://leetcode.cn/problems/distribute-candies-to-people)【循环队列分糖果】
> 知识点：按照题目要求，数组会被分割成若干组，且每一组的判断/处理逻辑是一样的【分组模拟；识别每组边界并复用相同处理逻辑】
- [1823. 找出游戏的获胜者](https://leetcode.cn/problems/find-the-winner-of-the-circular-game)【队列模拟】
- [2332. 坐上公交的最晚时间](https://leetcode.cn/problems/the-latest-time-to-catch-a-bus)【双指针-易错模拟题】
- [2760. 最长奇偶子数组](https://leetcode.cn/problems/longest-even-odd-subarray-with-threshold)【线性扫描分组；遇到不满足阈值或奇偶条件的位置重新开始】
- [2808. 使循环数组所有元素相等的最少秒数](https://leetcode.cn/problems/minimum-seconds-to-equalize-a-circular-array)【按值分组 + 环形距离；计算相同值出现位置之间的最大间隔】


- [253. 会议室 II](https://leetcode.cn/problems/meeting-rooms-ii)【按开始时间扫描；最小堆维护占用会议室的最早结束时间，堆大小即所需会议室数】

- [1834. 单线程 CPU](https://leetcode.cn/problems/single-threaded-cpu)【时间推进；将已到达任务加入最小堆，按处理时间、编号依次选择】

- [2402. 会议室 III](https://leetcode.cn/problems/meeting-rooms-iii)【双最小堆：`occupied` 按结束时间维护占用会议室，`ready` 按编号维护空闲会议室；无空闲时延后到最早释放时刻】

- [443. 压缩字符串](https://leetcode.cn/problems/string-compression)【分组识别后原地编码】

- [54. 螺旋矩阵](https://leetcode.cn/problems/spiral-matrix)【四边界收缩；$O(1)$ 额外空间遍历】

- [59. 螺旋矩阵 II](https://leetcode.cn/problems/spiral-matrix-ii)【边界遍历改为填值】

- [71. 简化路径](https://leetcode.cn/problems/simplify-path)【栈 + 字符串分割】

- [150. 逆波兰表达式求值](https://leetcode.cn/problems/evaluate-reverse-polish-notation)【模式：后缀表达式计算；核心：遇到运算符弹出两数计算，注意减/除顺序】

- [394. 字符串解码](https://leetcode.cn/problems/decode-string)【栈模拟嵌套结构】

- [289. 生命游戏](https://leetcode.cn/problems/game-of-life)【位编码同时保存旧状态和新状态】

- [498. 对角线遍历](https://leetcode.cn/problems/diagonal-traverse)【方向切换与边界】

- [1496. 判断路径是否相交](https://leetcode.cn/problems/path-crossing)【坐标模拟 + 哈希集合；每一步后检查是否已访问】

### 7. 贪心与构造

模板见[基础算法手册第 7 节](01-基础算法.md#7-贪心与构造)。

> 做题时先回答：**当前舍弃的选择，为什么以后不可能更优？** 能用交换论证、不变量或单调边界回答，才适合贪心。

#### 7.1 区间调度与排序配对

- [56. 合并区间](https://leetcode.cn/problems/merge-intervals)【按起点排序后只维护当前合并区间】
- [57. 插入区间](https://leetcode.cn/problems/insert-interval)【利用区间有序性分段处理】
- [435. 无重叠区间](https://leetcode.cn/problems/non-overlapping-intervals)【优先保留结束最早的区间】
- [452. 用最少数量的箭引爆气球](https://leetcode.cn/problems/minimum-number-of-arrows-to-burst-balloons)【每次选择当前重叠区间的最右公共点】
- [406. 根据身高重建队列](../src/leetcode/数据结构/406_queue_reconstruction_by_height.cc)【排序 + 贪心；按身高和前方人数逐步放置】
- [3111. 覆盖所有点的最少矩形数目](https://leetcode.cn/problems/minimum-rectangles-to-cover-points)【按横坐标排序，尽可能延长当前覆盖范围】


- [455. 分发饼干](https://leetcode.cn/problems/assign-cookies)【排序 + 双指针；优先用最小可满足的饼干匹配当前胃口】
- [910. 最小差值 II](https://leetcode.cn/problems/smallest-range-ii)【排序后枚举唯一可能的分界点】
- [2007. 从双倍数组中还原原数组](https://leetcode.cn/problems/find-original-array-from-doubled-array)【从小到大优先匹配当前数的两倍】
- [2009. 使数组连续的最少操作数](https://leetcode.cn/problems/minimum-number-of-operations-to-make-array-continuous)【排序去重后维护最长合法值域窗口】
- [2576. 求出最多标记下标](https://leetcode.cn/problems/find-the-maximum-number-of-marked-indices)【小值依次匹配满足条件的最小大值】
- [3789. 采购的最小花费](https://leetcode.cn/problems/minimum-cost-to-acquire-required-items)【比较组合定价的边际成本后优先购买】


#### 7.2 可达范围与边界淘汰

- [11. 盛最多水的容器](https://leetcode.cn/problems/container-with-most-water)【移动短板；短板不动无法得到更优解】
- [42. 接雨水](https://leetcode.cn/problems/trapping-rain-water)【处理较低边界；其蓄水上界已被确定】
- [45. 跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii)【维护当前层可达边界与下一层最远位置，维护当前cur_max_dis,全局 max_dis】
- [55. 跳跃游戏](https://leetcode.cn/problems/jump-game)【维护最远可达位置】
- [134. 加油站](https://leetcode.cn/problems/gas-station)【失败起点到失败点之间的起点均可跳过,维护 total_net,cur_net】
- [135. 分发糖果](https://leetcode.cn/problems/candy)【左右各扫一次，分别满足单侧局部约束】
- [1793. 好子数组的最大分数](https://leetcode.cn/problems/maximum-score-of-a-good-subarray)【向较高一侧扩张，尽量延缓最小值下降】
- [2216. 美化数组的最少删除数](https://leetcode.cn/problems/minimum-deletions-to-make-array-beautiful)【冲突时删除当前元素，保留更早的可用位置】
- [2332. 坐上公交的最晚时间](https://leetcode.cn/problems/the-latest-time-to-catch-a-bus)【模拟后从最后可行时刻向前避开已占用时间】


- [763. 划分字母区间](https://leetcode.cn/problems/partition-labels)【维护已扫描字符的最远结束位置，到达边界才分段】

#### 7.3 双向约束与贡献分配

- [300. 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence)【维护各长度的最小结尾；更小结尾总是不劣】
- [517. 超级洗衣机](https://leetcode.cn/problems/super-washing-machines)【用前缀盈亏刻画跨边界的最低传输量】
- [769. 最多能完成排序的块](https://leetcode.cn/problems/max-chunks-to-make-sorted)【前缀最大值等于下标时可安全分块】


- [409. 最长回文串](https://leetcode.cn/problems/longest-palindrome)【所有成对字符可保留，至多留一个奇数频次作中心】
- [1702. 修改后的最大二进制字符串](https://leetcode.cn/problems/maximum-binary-string-after-change)【归纳操作后的唯一最优形态】
- [2818. 操作使得分最大](https://leetcode.cn/problems/apply-operations-to-maximize-score)【单调栈算贡献次数，优先使用更大数】
- [2897. 对数组执行操作使平方和最大](https://leetcode.cn/problems/apply-operations-on-array-to-maximize-sum-of-squares)【平方凸性；将高位尽量集中】


- [122. 买卖股票的最佳时机 II](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii)【无限次交易；累加所有正向价格差】

#### 7.4 堆驱动选择与反悔

> 先按时间或阈值排序，把当前可用对象加入候选堆；再依据目标函数取堆顶。最小堆通常用于“最早释放”或“最小代价”，最大堆通常用于“最大边际收益”或“反悔时淘汰最差选择”。

- [252. 会议室](https://leetcode.cn/problems/meeting-rooms)【按开始时间排序；相邻区间的前一结束时间晚于后一开始时间即发生折叠】
- [630. 课程表 III](https://leetcode.cn/problems/course-schedule-iii)【按结束时间选择课程；超时则用最大堆移除耗时最长课程，实现反悔】
- [1792. 最大平均通过率](https://leetcode.cn/problems/maximum-average-pass-ratio)【最大堆维护每次新增一名通过学生带来的边际收益，优先投入收益最大的班级】
- [1851. 包含每个查询的最小区间](https://leetcode.cn/problems/minimum-interval-to-include-each-query)【排序查询；最小堆维护已开始且尚能覆盖当前查询的候选区间】
- [502. IPO](https://leetcode.cn/problems/ipo)【双堆贪心；按资本解锁项目，用最大堆选择当前收益最高项目】
- [621. 任务调度器](../src/leetcode/基础算法/621_least_interval.cc)【贪心 + 优先队列；按任务频次安排冷却周期】
- [871. 最低加油次数](../src/leetcode/搜索/871_minimum_refueling_stops.cc)【贪心 + 最大堆；需要加油时选择经过的最大油量】


#### 7.5 单调栈与字典序构造

> 从左到右扫描并维护单调栈。若当前元素比栈顶更优，且栈顶被淘汰后仍能满足长度、去重等约束，就弹出栈顶；被弹出的劣候选不会再进入最优答案。与“求下一个更大元素”的单调栈不同，这里的弹栈是构造最优解的贪心决策。

- [316. 去除重复字母](https://leetcode.cn/problems/remove-duplicate-letters)【最小字典序 + 去重；当前字母更小时，弹出仍会在后面出现的较大栈顶字母】
- [321. 拼接最大数](https://leetcode.cn/problems/create-maximum-number)【与 402 方向相反；在可删除次数内弹出较小栈顶，构造最大字典序子序列后归并】
- [402. 移掉 K 位数字](https://leetcode.cn/problems/remove-k-digits)【最小字典序数值；在删除次数允许时，弹出大于当前数字的栈顶】
- [768. 最多能完成排序的块 II](https://leetcode.cn/problems/max-chunks-to-make-sorted-ii)【单调栈维护每个块的最大值；当前值破坏块间有序性时，弹栈合并冲突块】
- [1081. 不同字符的最小子序列](https://leetcode.cn/problems/smallest-subsequence-of-distinct-characters)【316 的等价模型；`inStack` 防重，剩余频次保证被弹字符还能补回】
- [1673. 找出最具竞争力的子序列](https://leetcode.cn/problems/find-the-most-competitive-subsequence)【固定长度的最小字典序；弹出较大栈顶时须保留足够元素填满长度 `k`】


#### 7.6 前后缀匹配与跨度优化

> 适用：`pattern` 是 `text` 的子序列，且目标需要最大化或最小化匹配位置之间的跨度。
>
> - 正向贪心：求每个字符最早匹配位置 `L[i]`。
> - 反向贪心：求每个字符最晚匹配位置 `R[i]`。
> - 跨度最大化：前一个字符取 `L[i - 1]`，后一个字符取 `R[i]`，答案为 `max(R[i] - L[i - 1])`。

- [4026. 工位的最大间隔](https://leetcode.cn/problems/maximum-gap-between-stations)【前后缀贪心匹配；最早/最晚匹配位置取极值以最大化相邻跨度】


#### 7.7 答案二分中的可行性检查

- [1482. 制作 m 束花所需的最少天数](https://leetcode.cn/problems/minimum-number-of-days-to-make-m-bouquets)【固定天数后从左到右尽早组成花束】
- [2560. 打家劫舍 IV](https://leetcode.cn/problems/house-robber-iv)【固定能力值后尽早选择不相邻房屋】
- [2812. 找出最安全路径](https://leetcode.cn/problems/find-the-safest-path-in-a-grid)【答案二分 + 图可达性；固定安全系数后检查合法格子是否连通，主模板见搜索专题】

### 8. 分治与归并统计

模板见[基础算法手册第 8 节](01-基础算法.md#8-分治与归并统计)。

> **核心逻辑**：
> 1. **分解 (Divide)**：将原问题拆分为规模较小、相互独立的子问题（如左右子树、数组半区）。
> 2. **解决 (Conquer)**：递归解决子问题，直到触及边界。
> 3. **合并 (Combine)**：将子问题的解合并为原问题的解（如归并排序的 `merge` 或 LCA 的状态上传）。

- [50. Pow(x, n)](https://leetcode.cn/problems/powx-n) 【模式：快速幂；将大指数拆分为一半计算，实现 $O(\log n)$】
- [101. 对称二叉树](https://leetcode.cn/problems/symmetric-tree) 【模式：镜像分治；判断 `L->left vs R->right` 且 `L->right vs R->left`】
- [105. 从前序与中序遍历序列构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal) 【模式：结构重建；利用前序定根，中序划分左右子树区间】
- [108. 将有序数组转换为二叉搜索树](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree) 【模式：二分构造；选取中点作为根，递归处理左右子区间】
- [148. 排序链表](https://leetcode.cn/problems/sort-list) 【模式：归并排序；快慢指针找中点 + 递归拆分 + 有序链表合并】
- [222. 完全二叉树的节点个数](https://leetcode.cn/problems/count-complete-tree-nodes) 【模式：属性统计；利用完全二叉树性质，通过高度差判断满二叉树并递归】
- [236. 二叉树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree) 【模式：状态上传；递归寻找左右子树中的目标，根据返回值决策】
- [493. 翻转对](../src/leetcode/基础算法/493_reverse_pairs.cc)【归并排序分治；在合并阶段统计跨区间翻转对】



- [315. 计算右侧小于当前元素的个数](https://leetcode.cn/problems/count-of-smaller-numbers-after-self)【归并排序 + 合并有序时统计右侧小于当前元素的数量】

- [327. 区间和的个数](../src/leetcode/数据结构/327_count_of_range_sum.cc)【前缀和 + 归并排序；统计满足范围约束的前缀和对】

- [229. 多数元素 II](https://leetcode.cn/problems/majority-element-ii)【摩尔投票法；维护两个候选与计数，再二次验证出现次数超过 `n / 3` 的元素】

- [240. 搜索二维矩阵 II](https://leetcode.cn/problems/search-a-2d-matrix-ii)【右上角起步的线性搜索】

## 2. 数据结构

按十二类数据结构维护完整题单与不同解法记录，与[数据结构复习手册](02-数据结构.md)同名同序。跨专题题保留历史记录，并按主要解法链接基础算法、搜索、DP、数学或图论专题。

### 1. 数组与矩阵

模板见[数据结构手册第 1 节](02-数据结构.md#1-数组与矩阵)。

- [48. 旋转图像](https://leetcode.cn/problems/rotate-image)【转置 + 水平翻转】
- [189. 轮转数组](https://leetcode.cn/problems/rotate-array)【三次翻转实现原地位移】
- [151. 反转字符串中的单词](https://leetcode.cn/problems/reverse-words-in-a-string)【双指针 + 局部翻转】
- [283. 移动零](https://leetcode.cn/problems/move-zeroes)【快慢指针原地压缩】
- [88. 合并两个有序数组](https://leetcode.cn/problems/merge-sorted-array)【从后向前双指针写入】
- [31. 下一个排列](https://leetcode.cn/problems/next-permutation)【找 pivot，再交换并反转后缀】
- [41. 缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive)【原地置换；将值放回对应下标】
- [54. 螺旋矩阵](https://leetcode.cn/problems/spiral-matrix)【四边界收缩；$O(1)$ 额外空间遍历】
- [73. 矩阵置零](https://leetcode.cn/problems/set-matrix-zeroes)【首行首列复用为标记位】
- [79. 单词搜索](https://leetcode.cn/problems/word-search)【临时改写网格标记访问，再恢复】
- [130. 被围绕的区域](https://leetcode.cn/problems/surrounded-regions)【从边界出发原地标记】
- [200. 岛屿数量](https://leetcode.cn/problems/number-of-islands)【DFS/BFS 沉岛，直接改写网格】
- [289. 生命游戏](https://leetcode.cn/problems/game-of-life)【位编码同时保存旧状态和新状态】
- [448. 找到所有数组中消失的数字](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array)【原地负号标记】
- [80. 删除有序数组中的重复项 II](https://leetcode.cn/problems/remove-duplicates-from-sorted-array-ii)【同向双指针；写入位置最多保留每个值两次】
- [41. 缺失的第一个正数](https://leetcode.cn/problems/first-missing-positive)【原地置换；将值放回对应下标】
- [268. 丢失的数字](https://leetcode.cn/problems/missing-number)【异或或等差求和】
- [448. 找到所有数组中消失的数字](https://leetcode.cn/problems/find-all-numbers-disappeared-in-an-array)【原地负号标记】
- [2028. 找出缺失的观测数据](https://leetcode.cn/problems/find-missing-observations)【总和约束下的余数分配】
- [136. 只出现一次的数字](https://leetcode.cn/problems/single-number)【异或抵消】
- [137. 只出现一次的数字 II](https://leetcode.cn/problems/single-number-ii)【位运算；逐位统计出现次数并对 3 取模恢复唯一数字】
- [260. 只出现一次的数字 III](https://leetcode.cn/problems/single-number-iii)【整体异或后按 lowbit 分组】
- [169. 多数元素](https://leetcode.cn/problems/majority-element)【摩尔投票法；抵消不同元素后，剩余候选即出现次数超过一半的元素】
- [229. 多数元素 II](https://leetcode.cn/problems/majority-element-ii)【摩尔投票法；维护两个候选与计数，再二次验证出现次数超过 `n / 3` 的元素】
- [162. 寻找峰值](https://leetcode.cn/problems/find-peak-element)【局部单调二分】
- [1901. 寻找峰值 II](https://leetcode.cn/problems/find-a-peak-element-ii)【二维二分】
- [15. 三数之和](https://leetcode.cn/problems/3sum)【排序 + 固定一数 + 双指针去重】
- [16. 最接近的三数之和](https://leetcode.cn/problems/3sum-closest)【排序 + 双指针维护最小差值】
- [18. 四数之和](https://leetcode.cn/problems/4sum)【排序 + 两层枚举 + 双指针去重】
- [167. 两数之和 II - 输入有序数组](https://leetcode.cn/problems/two-sum-ii-input-array-is-sorted)【有序数组对撞双指针】
- [923. 三数之和的多种可能](https://leetcode.cn/problems/3sum-with-multiplicity)【排序/计数 + 组合计数】
- [2824. 统计和小于目标的下标对数目](https://leetcode.cn/problems/count-pairs-whose-sum-is-less-than-target)【排序 + 双指针计数】
- [56. 合并区间](https://leetcode.cn/problems/merge-intervals)【模式：区间合并；核心：按起点排序，维护 `[L, R]`，利用 `l <= cur_right` 动态扩展右边界】
- [57. 插入区间](https://leetcode.cn/problems/insert-interval)【模式：分类讨论；核心：将区间分为“左侧不重叠”、“中间重叠合并”、“右侧不重叠”三部分处理】
- [228. 汇总区间](https://leetcode.cn/problems/summary-ranges)【模式：分组循环 / 双指针；核心：识别连续数字序列的断点】
- [252. 会议室](https://leetcode.cn/problems/meeting-rooms)【按开始时间排序；相邻区间的前一结束时间晚于后一开始时间即发生重叠】
- [253. 会议室 II](https://leetcode.cn/problems/meeting-rooms-ii)【模式：上下车/差分思想；核心：将起点看作 +1，终点看作 -1，求最大并发数；或利用小顶堆维护当前结束时间】
- [435. 无重叠区间](https://leetcode.cn/problems/non-overlapping-intervals)【模式：贪心留空；核心：按终点排序，尽量保留先结束的区间，以给后续留出更多空间】
- [452. 用最少数量的箭引爆气球](https://leetcode.cn/problems/minimum-number-of-arrows-to-burst-balloons)【模式：区间交集；核心：按终点排序，贪心选择重叠区域的边缘】
- [2580. 统计将重叠区间合并成组的方案数](https://leetcode.cn/problems/count-ways-to-group-overlapping-ranges)【模式：区间合并 + 组合数学；核心：合并后得到 m 个独立连通块，结果为 $2^m$】
- [3111. 覆盖所有点的最少矩形数目](https://leetcode.cn/problems/minimum-rectangles-to-cover-points)【按横坐标排序，尽可能延长当前覆盖范围】
- [53. 最大子数组和](https://leetcode.cn/problems/maximum-subarray)【Kadane 算法】
- [152. 乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray)【维护最大值和最小值】
- [209. 长度最小的子数组](https://leetcode.cn/problems/minimum-size-subarray-sum)【正数数组滑动窗口；窗口和达到目标后收缩左边界以更新最短长度】
- [689. 三个无重叠子数组的最大和](https://leetcode.cn/problems/maximum-sum-of-3-non-overlapping-subarrays)【动态规划】
- [918. 环形子数组的最大和](https://leetcode.cn/problems/maximum-sum-circular-subarray)【Kadane 算法变形】
- [2760. 最长奇偶子数组](https://leetcode.cn/problems/longest-even-odd-subarray-with-threshold)【枚举/分组】
- [2962. 统计最大元素出现至少 K 次的子数组](https://leetcode.cn/problems/count-subarrays-where-max-element-appears-at-least-k-times)【滑动窗口】
- [2970. 统计移除递增子数组的数目 I](https://leetcode.cn/problems/count-the-number-of-incremovable-subarrays-i)【双指针】
- [300. 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence)【二分 + 贪心】
- [392. 判断子序列](https://leetcode.cn/problems/is-subsequence)【双指针】
- [516. 最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence)【动态规划】
- [1143. 最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence)【动态规划】
- [2407. 最长递增子序列 II](https://leetcode.cn/problems/longest-increasing-subsequence-ii)【线段树优化】
- [2842. 统计一个字符串的 k 子序列美丽值最大的数目](https://leetcode.cn/problems/count-k-subsequences-of-a-string-with-maximum-beauty)【组合数学】
- [2901. 最长相邻不相等子序列 II](https://leetcode.cn/problems/longest-unequal-adjacent-groups-subsequence-ii)【动态规划】
- [2915. 和为目标值的最长子序列的长度](https://leetcode.cn/problems/length-of-the-longest-subsequence-that-sums-to-target)【动态规划】
- [2926. 平衡子序列的最大和](https://leetcode.cn/problems/maximum-balanced-subsequence-sum)【动态规划】
- [3098. 求出所有子序列的能量和](https://leetcode.cn/problems/find-the-sum-of-subsequence-powers)【动态规划】
- [36. 有效的数独](https://leetcode.cn/problems/valid-sudoku)【行、列与九宫格状态统计】
- [48. 旋转图像](https://leetcode.cn/problems/rotate-image)【转置 + 水平翻转】
- [51. N 皇后](https://leetcode.cn/problems/n-queens)【棋盘回溯 + 列与对角线标记】
- [52. N 皇后 II](https://leetcode.cn/problems/n-queens-ii)【棋盘回溯计数】
- [54. 螺旋矩阵](https://leetcode.cn/problems/spiral-matrix)【四边界收缩】
- [73. 矩阵置零](https://leetcode.cn/problems/set-matrix-zeroes)【首行首列标记】
- [74. 搜索二维矩阵](https://leetcode.cn/problems/search-a-2d-matrix)【二分查找】
- [79. 单词搜索](https://leetcode.cn/problems/word-search)【网格回溯 + 原地标记】
- [120. 三角形最小路径和](https://leetcode.cn/problems/triangle)【二维动态规划】
- [130. 被围绕的区域](https://leetcode.cn/problems/surrounded-regions)【边界 DFS/BFS 标记】
- [200. 岛屿数量](https://leetcode.cn/problems/number-of-islands)【网格 DFS/BFS】
- [221. 最大正方形](https://leetcode.cn/problems/maximal-square)【二维动态规划】
- [1277. 统计全为 1 的正方形子矩阵](https://leetcode.cn/problems/count-square-submatrices-with-all-ones)【二维 DP；以当前位置为右下角的最大边长累加到答案】
- [240. 搜索二维矩阵 II](https://leetcode.cn/problems/search-a-2d-matrix-ii)【右上角起步的线性搜索】
- [289. 生命游戏](https://leetcode.cn/problems/game-of-life)【原地状态编码】
- [407. 接雨水 II](https://leetcode.cn/problems/trapping-rain-water-ii)【优先队列 BFS】
- [909. 蛇梯棋](https://leetcode.cn/problems/snakes-and-ladders)【二维坐标映射 + BFS】
- [1329. 将矩阵按对角线排序](https://leetcode.cn/problems/sort-the-matrix-diagonally)【按对角线分组排序】
- [1901. 寻找峰值 II](https://leetcode.cn/problems/find-a-peak-element-ii)【二维二分】
- [2258. 逃离火灾](https://leetcode.cn/problems/escape-the-spreading-fire)【网格多源 BFS + 二分】
- [2713. 矩阵中严格递增的单元格数](https://leetcode.cn/problems/maximum-strictly-increasing-cells-in-a-matrix)【动态规划】
- [2812. 找出最安全路径](https://leetcode.cn/problems/find-the-safest-path-in-a-grid)【网格多源 BFS】
- [2850. 将石头分散到网格图的最少移动次数](https://leetcode.cn/problems/minimum-moves-to-spread-stones-over-grid)【状态压缩搜索】
- [3127. 构造相同颜色的正方形](https://leetcode.cn/problems/make-a-square-with-the-same-color)【枚举 2×2 子矩阵】
- [3148. 矩阵中的最大得分](https://leetcode.cn/problems/maximum-difference-score-in-a-grid)【动态规划】
- [3212. 统计 X 和 Y 频数相等的子矩阵数量](https://leetcode.cn/problems/count-submatrices-with-equal-frequency-of-x-and-y)【二维前缀和】
- [5. 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring)【中心扩展或 Manacher】
- [9. 回文数](https://leetcode.cn/problems/palindrome-number)【反转后一半数字，避免整数溢出】
- [LCR 086. 分割回文串](https://leetcode.cn/problems/M99OJA)【回溯枚举 + 回文判定】
- [LCR 094. 少回文分割](https://leetcode.cn/problems/omKAoA)【回文预处理 + 动态规划】
- [266. 判断一个字符串是否是回文排列](https://leetcode.cn/problems/palindrome-permutation)【统计奇数频次】
- [409. 最长回文串](https://leetcode.cn/problems/longest-palindrome)【贪心使用成对字符】
- [516. 最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence)【区间动态规划】
- [6942. 树中可以形成回文的路径数](https://leetcode.cn/problems/count-paths-that-can-form-a-palindrome-in-a-tree)【位掩码记录字符奇偶性】
- [3. 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters)【滑动窗口 + 哈希表】
- [5. 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring)【中心扩展或 Manacher】
- [22. 括号生成](https://leetcode.cn/problems/generate-parentheses)【回溯 + 括号余额】
- [30. 串联所有单词的子串](https://leetcode.cn/problems/substring-with-concatenation-of-all-words)【分组滑动窗口 + 词频统计】
- [65. 有效数字](https://leetcode.cn/problems/valid-number)【有限状态模拟】
- [76. 最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring)【滑动窗口 + 频次计数】
- [LCR 086. 分割回文串](https://leetcode.cn/problems/M99OJA)【回溯 + 回文判定】
- [LCR 094. 少回文分割](https://leetcode.cn/problems/omKAoA)【动态规划】
- [97. 交错字符串](https://leetcode.cn/problems/interleaving-string)【字符串DP】
- [127. 单词接龙](https://leetcode.cn/problems/word-ladder)【双向 BFS + 中间状态】
- [151. 反转字符串中的单词](https://leetcode.cn/problems/reverse-words-in-a-string)【双指针 + 局部翻转】
- [205. 同构字符串](https://leetcode.cn/problems/isomorphic-strings)【双向字符映射】
- [266. 判断一个字符串是否是回文排列](https://leetcode.cn/problems/palindrome-permutation)【统计奇数频次】
- [290. 单词规律](https://leetcode.cn/problems/word-pattern)【单词与字符双向映射】
- [387. 字符串中的第一个唯一字符](https://leetcode.cn/problems/first-unique-character-in-a-string)【频次统计 + 二次遍历】
- [392. 判断子序列](https://leetcode.cn/problems/is-subsequence)【双指针】
- [409. 最长回文串](https://leetcode.cn/problems/longest-palindrome)【字符频次 + 贪心】
- [91. 解码方法](https://leetcode.cn/problems/decode-ways)【线性 DP；按一位和两位数字的合法性转移】
- [139. 单词拆分](https://leetcode.cn/problems/word-break)【DP + 哈希集合；`dp[i]` 表示前缀是否可拆分】
- [140. 单词拆分 II](https://leetcode.cn/problems/word-break-ii)【记忆化 DFS；枚举可切分单词并缓存后缀结果】
- [647. 回文子串](https://leetcode.cn/problems/palindromic-substrings)【中心扩展；枚举奇偶中心统计回文数量】
- [415. 字符串相加](https://leetcode.cn/problems/add-strings)【模拟竖式加法】
- [516. 最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence)【区间动态规划】
- [1702. 修改后的最大二进制字符串](https://leetcode.cn/problems/maximum-binary-string-after-change)【贪心构造】
- [2707. 字符串中的额外字符](https://leetcode.cn/problems/extra-characters-in-a-string)【动态规划】
- [2842. 统计一个字符串的 k 子序列美丽值最大的数目](https://leetcode.cn/problems/count-k-subsequences-of-a-string-with-maximum-beauty)【组合数学 + 频次】
- [2851. 字符串 K 次转换等于目标串的方案数量](https://leetcode.cn/problems/string-transformation)【KMP + 矩阵快速幂】
- [2896. 执行操作使两个字符串相等](https://leetcode.cn/problems/apply-operations-to-make-two-strings-equal)【动态规划】
- [2930. 重新排列后包含指定子字符串的字符串数目](https://leetcode.cn/problems/number-of-strings-which-can-be-rearranged-to-contain-substring)【组合计数】
- [3144. 分割字符频率相等的最少子字符串](https://leetcode.cn/problems/minimum-substring-partition-of-equal-frequency)【动态规划】
- [3211. 生成不含相邻零的二进制字符串](https://leetcode.cn/problems/generate-binary-strings-without-adjacent-zeros)【回溯】
- [3291. 形成目标字符串需要的最少字符串数 I](https://leetcode.cn/problems/minimum-number-of-valid-strings-to-form-target-i)【Trie + 动态规划】
- [3463. 判断操作后字符串中的数字是否相等 II](https://leetcode.cn/problems/check-if-digits-are-equal-in-string-after-operations-ii)【组合数学 + 模运算】

### 2. 哈希表与集合

模板见[数据结构手册第 2 节](02-数据结构.md#2-哈希表与集合)。

- [217. 存在重复元素](https://leetcode.cn/problems/contains-duplicate)【哈希集合判重】
- [219. 存在重复元素 II](https://leetcode.cn/problems/contains-duplicate-ii)【固定窗口哈希】
- [128. 最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence)【哈希集合；仅从连续段起点扩展】
- [1. 两数之和](https://leetcode.cn/problems/two-sum)【哈希表记录已遍历元素】
- [454. 四数相加 II](https://leetcode.cn/problems/4sum-ii)【两两配对和 + 哈希表】
- [1679. K 和数对的最大数目](https://leetcode.cn/problems/max-number-of-k-sum-pairs)【哈希计数或排序双指针】
- [560. 和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k)【前缀和 + 哈希表】
- [3404. 统计特殊子序列的数目](https://leetcode.cn/problems/count-special-subsequences)【枚举/哈希表】
- [49. 字母异位词分组](https://leetcode.cn/problems/group-anagrams)【排序或频次作为哈希键】
- [242. 有效的字母异位词](https://leetcode.cn/problems/valid-anagram)【字符频次计数】
- [383. 赎金信](https://leetcode.cn/problems/ransom-note)【字符频次计数】

### 3. 栈、队列与基础模拟

模板见[数据结构手册第 3 节](02-数据结构.md#3-栈队列与基础模拟)。

- [20. 有效的括号](https://leetcode.cn/problems/valid-parentheses)【栈匹配】
- [71. 简化路径](https://leetcode.cn/problems/simplify-path)【栈 + 字符串分割】
- [394. 字符串解码](https://leetcode.cn/problems/decode-string)【栈模拟嵌套结构】
- [20. 有效的括号](https://leetcode.cn/problems/valid-parentheses)【模式：括号匹配；核心：利用栈的 LIFO 特性处理嵌套关系】
- [71. 简化路径](https://leetcode.cn/problems/simplify-path)【模式：路径模拟；核心：遇到 `..` 执行出栈，配合 `stringstream` 拆分单词】
- [150. 逆波兰表达式求值](https://leetcode.cn/problems/evaluate-reverse-polish-notation)【模式：后缀表达式计算；核心：遇到运算符弹出两数计算，注意减/除顺序】
- [227. 基本计算器 II](https://leetcode.cn/problems/basic-calculator-ii)【栈模拟；借助前一运算符处理乘除优先级】
- [772. 基本计算器 III](https://leetcode.cn/problems/basic-calculator-iii)【递归下降/栈模拟；用递归处理括号并维护运算优先级】
- [155. 最小栈](https://leetcode.cn/problems/min-stack)【模式：双栈/辅助栈；核心：同步维护一个“当前的最小值”栈】
- [224. 基本计算器](https://leetcode.cn/problems/basic-calculator)【模式：符号栈模拟；核心：利用栈维护当前括号层级的“全局正负号”，实现 $O(n)$ 一次遍历展开括号】
- [232. 用栈实现队列](https://leetcode.cn/problems/implement-queue-using-stacks)【模式：双栈翻转；核心：利用入栈和出栈两个容器实现 FIFO】
- [394. 字符串解码](https://leetcode.cn/problems/decode-string)【模式：多栈状态存取；核心：分别用栈存储当前的倍数 `cnt` 和已拼出的 `string`】
- [769. 最多能完成排序的块](https://leetcode.cn/problems/max-chunks-to-make-sorted)【模式：贪心模拟；核心：维护当前最大值，若 `max == index` 则可分块】
- [2216. 美化数组的最少删除数](https://leetcode.cn/problems/minimum-deletions-to-make-array-beautifu)【模式：相邻元素冲突；核心：贪心删除或栈模拟相邻不同】
- [2818. 操作使得分最大](https://leetcode.cn/problems/apply-operations-to-maximize-score)【模式：组合应用；核心：质因数分解 + 贡献度计数 + 单调栈】
- [155. 最小栈](https://leetcode.cn/problems/min-stack)【模式：双栈辅助；实现 $O(1)$ 获取最小值】
- [232. 用栈实现队列](https://leetcode.cn/problems/implement-queue-using-stacks)【模式：双栈翻转；实现 FIFO 逻辑】
- [622. 设计循环队列](https://leetcode.cn/problems/design-circular-queue)【模式：数组模拟；注意首尾指针的取模处理】
- [641. 设计循环双端队列](https://leetcode.cn/problems/design-circular-deque)【模式：数组模拟；支持两端插入与删除】

### 4. 单调栈与单调队列

模板见[数据结构手册第 4 节](02-数据结构.md#4-单调栈与单调队列)。

- [862. 和至少为 K 的最短子数组](https://leetcode.cn/problems/shortest-subarray-with-sum-at-least-k)【前缀和 + 单调队列】
- [907. 子数组的最小值之和](https://leetcode.cn/problems/sum-of-subarray-minimums)【单调栈 + 贡献法】
- [1793. 好子数组的最大分数](https://leetcode.cn/problems/maximum-score-of-a-good-subarray)【双指针/贪心】
- [85. 最大矩形](https://leetcode.cn/problems/maximal-rectangle)【柱状图转化；逐行累积高度后用单调栈求最大矩形】
- [496. 下一个更大元素 I](https://leetcode.cn/problems/next-greater-element-i)【模式：单调递减栈；核心：在栈中保留尚未找到“下一个更大数”的元素】
- [503. 下一个更大元素 II](https://leetcode.cn/problems/next-greater-element-ii)【模式：循环数组；核心：通过遍历两遍数组模拟环形结构】
- [739. 每日温度](https://leetcode.cn/problems/daily-temperatures)【模式：距离计算；核心：栈中存储索引，用于计算下标差值】
- [901. 股票价格跨度](https://leetcode.cn/problems/online-stock-span)【模式：在线单调栈；核心：将历史跨度累加，实现 $O(1)$ 的平均查询】
- [84. 柱状图中最大的矩形](https://leetcode.cn/problems/largest-rectangle-in-histogram)【模式：左右扩展边界；核心：利用单调栈一次性确定每个柱子的左、右边界，求最大矩形面积】
- [768. 最多能完成排序的块 II](https://leetcode.cn/problems/max-chunks-to-make-sorted-ii)【模式：单调栈维护块极值；核心：栈中每个元素代表一个“块”的最大值，重叠则合并】
- [907. 子数组的最小值之和](https://leetcode.cn/problems/sum-of-subarray-minimums)【模式：贡献度法；核心：计算每个元素作为最小值的区间覆盖范围 $(i-L)*(R-i)$】
- [2866. 美丽塔 II](https://leetcode.cn/problems/beautiful-towers-ii)【模式：前后缀单调栈；核心：分别计算左侧和右侧的单调递增和，最后枚举顶点取 Max】
- [剑指 Offer 59 - II. 队列的最大值](https://leetcode.cn/problems/dui-lie-de-zui-da-zhi-lcof)【队列 + 双端队列 + 单调队列】
- [239. 滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum) 【双端单调递减队列】
- [LCR 184. 设计自助结算系统](https://leetcode.cn/problems/dui-lie-de-zui-da-zhi-lcof)【单调队列；用队列维护顺序并用递减双端队列维护最大值】
- [862. 和至少为 K 的最短子数组](https://leetcode.cn/problems/shortest-subarray-with-sum-at-least-k)【前缀和 + 单调队列；处理包含负数的最短区间和】
- [剑指 Offer 59 - II. 队列的最大值](https://leetcode.cn/problems/dui-lie-de-zui-da-zhi-lcof)【模式：单调队列；实现 $O(1)$ 获取队列最大值】

- [1438. 绝对差不超过限制的最长连续子数组](https://leetcode.cn/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit)【两个单调队列维护最大最小值】

- [1696. 跳跃游戏 VI](https://leetcode.cn/problems/jump-game-vi)【单调队列维护窗口 DP 转移】

### 5. 堆与动态顺序统计

模板见[数据结构手册第 5 节](02-数据结构.md#5-堆与动态顺序统计)。

- [1851. 包含每个查询的最小区间](https://leetcode.cn/problems/minimum-interval-to-include-each-query)【排序查询 + 最小堆维护候选区间】
- [378. 有序矩阵中第 K 小的元素](../src/leetcode/搜索/378_kth_smallest_in_sorted_matrix.cc)【值域二分或堆；统计矩阵中不大于中值的元素数量】
- [295. 数据流的中位数](https://leetcode.cn/problems/find-median-from-data-stream)【最大堆 + 最小堆】
- [480. 滑动窗口中位数](https://leetcode.cn/problems/sliding-window-median)【双堆 + 延迟删除；维护窗口两半元素数量平衡】
- [703. 数据流中的第 K 大元素](https://leetcode.cn/problems/kth-largest-element-in-a-stream)【大小为 `k` 的最小堆；堆顶即第 K 大元素】
- [1823. 找出游戏的获胜者](https://leetcode.cn/problems/find-the-winner-of-the-circular-game)【队列模拟】
- [1792. 最大平均通过率](https://leetcode.cn/problems/maximum-average-pass-ratio)【最大堆；每次选择增加通过学生后边际收益最大的班级】
- [1834. 单线程 CPU](https://leetcode.cn/problems/single-threaded-cpu)【最小堆；按到达时间加入任务并按处理时间、编号选择】
- [2810. 故障键盘](https://leetcode.cn/problems/faulty-keyboard)【deque 模拟】
- [23. 合并 K 个升序链表](https://leetcode.cn/problems/merge-k-sorted-lists)【分治归并/最小堆；每次合并两个有序链表或弹出当前最小节点】
- [215. 数组中的第 K 个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array)【快速选择/最小堆；平均 $O(n)$ 定位第 K 大元素】
- [347. 前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements)【频次统计 + 堆或桶排序；提取高频元素】

### 6. 链表

模板见[数据结构手册第 6 节](02-数据结构.md#6-链表)。

- [61. 旋转链表](https://leetcode.cn/problems/rotate-list)【成环解环；先连成环再在 $n-(k\%n)$ 处断开】
- [287. 寻找重复数](https://leetcode.cn/problems/find-the-duplicate-number)【快慢指针找环】
- [2. 两数相加](https://leetcode.cn/problems/add-two-numbers)【模式：模拟加法；注意进位处理与 Dummy Node 的使用】
- [25. K 个一组翻转链表](https://leetcode.cn/problems/reverse-nodes-in-k-group)【模式：分段翻转；核心：先求长度确定组数，利用“头插法”在 $O(n)$ 时间 $O(1)$ 空间内完成翻转】
- [83. 删除排序链表中的重复元素](https://leetcode.cn/problems/remove-duplicates-from-sorted-list)【一次遍历；相等节点直接跳过，仅保留一个】
- [82. 删除排序链表中的重复元素 II](https://leetcode.cn/problems/remove-duplicates-from-sorted-list-ii)【模式：三指针去重；核心：利用 Dummy 节点，彻底跳过重复项】
- [92. 反转链表 II](https://leetcode.cn/problems/reverse-linked-list-ii)【模式：局部反转；核心：头插法实现一次遍历反转】
- [160. 相交链表](https://leetcode.cn/problems/intersection-of-two-linked-lists)【模式：双指针同步；核心：`a+c+b = b+c+a`，消除长度差实现首遇】
- [206. 反转链表](https://leetcode.cn/problems/reverse-linked-list)【模式：迭代反转；核心：利用 `pre`, `cur`, `next` 三指针完成原地调向】
- [24. 两两交换链表中的节点](../src/leetcode/基础算法/模拟/24_swap_nodes_in_pairs.cc)【链表分段操作；用哨兵节点和指针调整完成相邻节点交换】
- [1721. 交换链表中的节点](https://leetcode.cn/problems/swapping-nodes-in-a-linked-list)【模式：快慢指针；核心：找倒数第 k 个节点与正数第 k 个节点进行交换】
- [19. 删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list)【模式：快慢指针；核心：利用 $n$ 步位移差定位倒数第 $n+1$ 个节点（前驱节点）】
- [61. 旋转链表](https://leetcode.cn/problems/rotate-list)【模式：成环解环；核心：先连成环再在 $n-(k\%n)$ 处断开，简化指针操作】
- [141. 环形链表](https://leetcode.cn/problems/linked-list-cycle)【模式：快慢指针；核心：利用步长差 $(2-1=1)$，在 $O(n)$ 时间 $O(1)$ 空间内检测链表是否有环】
- [142. 环形链表 II](https://leetcode.cn/problems/linked-list-cycle-ii)【模式：双指针追赶；核心：相遇后将一指针归零，同步慢走寻找环入口】
- [287. 寻找重复数](https://leetcode.cn/problems/find-the-duplicate-number)【模式：映射找环；将数组索引视为链表指针，转化为环入口问题】
- [876. 链表的中间结点](https://leetcode.cn/problems/middle-of-the-linked-list)【模式：快慢指针；核心：`fast` 走两步 `slow` 走一步，`fast` 到头时 `slow` 在中点】
- [234. 回文链表](../src/leetcode/数据结构/234_palindrome_linked_list.cc)【快慢指针 + 反转链表；`O(1)` 额外空间判断回文】
- [21. 合并两个有序链表](https://leetcode.cn/problems/merge-two-sorted-lists)【模式：双指针归并；合并有序链表的基础】
- [86. 分隔链表](https://leetcode.cn/problems/partition-list)【模式：双链表拆分；将节点按大小分拨到两个哑节点链表，最后首尾相连】
- [147. 对链表进行插入排序](https://leetcode.cn/problems/insertion-sort-list)【模式：插入排序；维护已排序部分，将新节点插入合适位置】
- [148. 链表归并排序](https://leetcode.cn/problems/sort-list)【模式：归并排序；核心：快慢指针找中点 + 递归合并】
- [143. 重排链表](../src/leetcode/基础算法/模拟/143_reorder_list.cc)【快慢指针、链表反转与交替合并】
- [138. 随机链表的复制](https://leetcode.cn/problems/copy-list-with-random-pointer)【模式：原地克隆；核心：`A->A'->B->B'` 插入法，实现 $O(1)$ 空间拷贝随机指针】
- [382. 链表随机节点](https://leetcode.cn/problems/linked-list-random-node)【模式：水塘抽样；核心：从未知长度流中等概率采样，确保概率为 $1/i$】

### 7. 二叉树遍历与结构操作

模板见[数据结构手册第 7 节](02-数据结构.md#7-二叉树遍历与结构操作)。

- [144. 二叉树的前序遍历](https://leetcode.cn/problems/binary-tree-preorder-traversal)【模式：栈迭代；先访问根节点，再依次压入右、左子树】
- [94. 二叉树的中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal)【模式：栈迭代；左孩子一路入栈，弹栈后访问右子树】
- [145. 二叉树的后序遍历](https://leetcode.cn/problems/binary-tree-postorder-traversal)【模式：栈迭代；按根、右、左访问后反转结果】
- [101. 对称二叉树](https://leetcode.cn/problems/symmetric-tree)【模式：分治；核心：判断 `L->left vs R->right` 且 `L->right vs R->left`】
- [102. 二叉树的层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal)【模式：BFS；核心：利用队列按层处理，`size` 控制当前层边界】
- [103. 二叉树的锯齿形层序遍历](https://leetcode.cn/problems/binary-tree-zigzag-level-order-traversal)【模式：BFS + Deque；核心：根据层数奇偶性决定从队头或队尾插入，规避显式翻转开销】
- [104. 二叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-binary-tree)【模式：DFS/回溯；核心：`max(left, right) + 1`】
- [199. 二叉树的右视图](https://leetcode.cn/problems/binary-tree-right-side-view)【模式：BFS / DFS；核心：BFS 记录层末节点，或 DFS 优先访问右子树并记录首次到达深度】
- [222. 完全二叉树的节点个数](https://leetcode.cn/problems/count-complete-tree-nodes)【模式：分治 + 完全二叉树性质；核心：利用左右子树高度差判断满二叉树，实现 $O(\log^2 n)$ 极速计数】
- [226. 翻转二叉树](https://leetcode.cn/problems/invert-binary-tree)【模式：递归/层序；核心：交换左右子节点，自底向上或自顶向下均可】
- [637. 二叉树的层平均值](https://leetcode.cn/problems/average-of-levels-in-binary-tree)【模式：BFS；核心：按层求和，注意利用 `long long` 防止累加溢出】
- [404. 左叶子之和](../src/leetcode/图论/404_sum_of_left_leaves.cc)【树形 DFS；识别左叶子并累计其节点值】
- [114. 二叉树展开为链表](https://leetcode.cn/problems/flatten-binary-tree-to-linked-list)【模式：递归/前驱节点；核心：将左子树插入右侧，注意清空左指针以防成环】
- [124. 二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum)【模式：树形 DP / 贡献度；核心：区分“节点作为转折点”与“节点作为贡献者”两种状态，利用 `max(0, gain)` 过滤负贡献】
- [112. 路径总和](https://leetcode.cn/problems/path-sum)【模式：DFS；维护当前路径和，到达叶子节点时校验】
- [113. 路径总和 II](https://leetcode.cn/problems/path-sum-ii)【模式：回溯；维护当前路径与路径和，命中目标后记录答案】
- [129. 求根节点到叶节点数字之和](https://leetcode.cn/problems/sum-root-to-leaf-numbers)【模式：DFS 路径累加；核心：利用 `x * 10 + node->val` 传递路径状态，推荐“结果上传”的纯函数写法】
- [236. 二叉树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree)【模式：DFS 递归；核心：利用返回值上传状态（自底向上聚合），实现无副作用的纯函数设计】
- [572. 另一棵树的子树](https://leetcode.cn/problems/subtree-of-another-tree)【模式：双重递归；核心：对每个节点调用 `isSameTree`】
- [1644. LCA II](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree-ii)【模式：计数 DFS；核心：需完整遍历以确认 p, q 是否均存在】
- [1123. 最深叶节点的最近公共祖先](../src/leetcode/图论/1123_lowest_common_ancestor_of_deepest_leaves.cc)【后序遍历与树形 DP；比较左右子树最深叶深度】
- [105. 从前序与中序遍历序列构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal)【模式：分治；核心：前序定根，中序分左右；优化：哈希表预处理索引实现 $O(n)$】
- [106. 从中序与后序遍历序列构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-inorder-and-postorder-traversal)【模式：分治；核心：后序定根，中序分左右】
- [117. 填充每个节点的下一个右侧节点指针 II](https://leetcode.cn/problems/populating-next-right-pointers-in-each-node-ii)【模式：层序遍历 / 链表模拟；核心：利用已建立的 `next` 指针作为“下一层”的驱动，实现 $O(1)$ 空间复杂度】
- [297. 二叉树的序列化与反序列化](../src/leetcode/图论/297_serialize_and_deserialize_binary_tree.cc)【树遍历与编码设计；保证空节点信息可恢复结构】
- [2673. 使二叉树所有路径值相等的最小代价](https://leetcode.cn/problems/make-costs-of-paths-equal-in-a-binary-tree)【模式：贪心/树形 DP；核心：自底向上平衡左右子树代价】

- [2003. 每棵子树内缺失的最小基因值](https://leetcode.cn/problems/smallest-missing-genetic-value-in-each-subtree)【历史记录；按本类状态定义练习】

- [437. 路径总和 III](https://leetcode.cn/problems/path-sum-iii)【任意起点向下；前缀和计数】

### 8. BST 与有序集合

模板见[数据结构手册第 8 节](02-数据结构.md#8-bst-与有序集合)。

- [220. 存在重复元素 III](https://leetcode.cn/problems/contains-duplicate-iii)【滑动窗口 + 有序集合】
- [653. 两数之和 IV - 输入 BST](https://leetcode.cn/problems/two-sum-iv-input-is-a-bst)【遍历 BST + 哈希集合】
- [729. 我的日程安排表 I](../src/leetcode/基础算法/模拟/729_my_calendar.cc)【有序集合；检查相邻区间是否重叠】
- [449. 序列化和反序列化二叉搜索树](../src/leetcode/图论/449_serialize_and_deserialize_bst.cc)【利用 BST 有序性编码；按前序序列和上下界恢复结构】
- [98. 验证二叉搜索树](https://leetcode.cn/problems/validate-binary-search-tree)【模式：中序遍历 / 分治；陷阱：需保证子树所有节点均在全局上下界内，而非仅满足局部父子关系】
- [108. 将有序数组转换为二叉搜索树](https://leetcode.cn/problems/convert-sorted-array-to-binary-search-tree)【模式：分治/二分构造；核心：选取中间节点作为根，确保左右子树高度平衡】
- [173. 二叉搜索树迭代器](https://leetcode.cn/problems/binary-search-tree-iterator)【模式：栈模拟中序遍历；核心：利用显式栈实现懒加载，确保 $O(h)$ 空间与均摊 $O(1)$ 时间】
- [LCR 193. 二叉搜索树的最近公共祖先](https://leetcode.cn/problems/er-cha-sou-suo-shu-de-zui-jin-gong-gong-zu-xian-lcof)【模式：数值比较；核心：利用 `root->val` 与 `p, q` 的大小关系快速剪枝】
- [230. 二叉搜索树中第 K 小的元素](https://leetcode.cn/problems/kth-smallest-element-in-a-bst)【模式：中序遍历；核心：利用 BST 中序递增特性，通过迭代法实现“早期停止”以优化性能；进阶：频繁查询可维护子树 size 实现 $O(h)$ 检索】
- [530. 二叉搜索树的最小绝对差](https://leetcode.cn/problems/minimum-absolute-difference-in-bst)【模式：中序遍历；核心：利用 BST 中序递增特性；进阶：Morris 遍历可实现 $O(1)$ 空间复杂度】
- [235. 二叉搜索树的最近公共祖先](../src/leetcode/图论/235_lowest_common_ancestor_of_a_binary_search_tree.cc)【BST 性质；根据节点值关系沿一条路径定位最近公共祖先】
- [701. 二叉搜索树中的插入操作](../src/leetcode/图论/701_insert_into_bst.cc)【BST 性质；沿比较路径找到插入位置】
- [450. 删除二叉搜索树中的节点](https://leetcode.cn/problems/delete-node-in-a-bst)【叶、单子、双子节点分别处理】

### 9. Trie 与字符串匹配

模板见[数据结构手册第 9 节](02-数据结构.md#9-trie-与字符串匹配)。

- [212. 单词搜索 II](https://leetcode.cn/problems/word-search-ii)【Trie + 网格回溯】
- [28. 找出字符串中第一个匹配项的下标](https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string)【KMP】
- [208. 实现 Trie（前缀树）](https://leetcode.cn/problems/implement-trie-prefix-tree)【前缀树】
- [211. 添加与搜索单词](https://leetcode.cn/problems/design-add-and-search-words-data-structure)【Trie + DFS】
- [212. 单词搜索 II](https://leetcode.cn/problems/word-search-ii)【Trie + 网格回溯】
- [208. 实现 Trie (前缀树)](https://leetcode.cn/problems/implement-trie-prefix-tree)【模式：多叉树；用于高效字符串检索与前缀匹配】
- [211. 添加与搜索单词](https://leetcode.cn/problems/design-add-and-search-words-data-structure)【模式：Trie + DFS；核心：利用递归处理 `.` 通配符的模糊匹配】
- [212. 单词搜索 II](https://leetcode.cn/problems/word-search-ii)【模式：Trie + 回溯；核心：将词典建模为 Trie，在网格回溯中同步移动 Trie 指针，实现多模式高效匹配】
- [421. 数组中两个数的最大异或值](https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array)【模式：0-1 Trie；利用二进制前缀树实现 $O(n \log C)$ 的异或极值查找】
- [676. 设计神奇字典](https://leetcode.cn/problems/implement-magic-dictionary)【模式：Trie + DFS；支持模糊匹配】
- [1707. 与数组中元素的最大异或值](https://leetcode.cn/problems/maximum-xor-with-an-element-from-array)【模式：离线查询 + 0-1 Trie】
- [1803. 统计异或值在范围内的数对有多少](https://leetcode.cn/problems/count-pairs-with-xor-in-a-range)【模式：0-1 Trie + 计数；类似于数位 DP 的统计思想】
- [28. 找出字符串中第一个匹配项的下标](https://leetcode.cn/problems/find-the-index-of-the-first-occurrence-in-a-string)【KMP】
- [3006. 找出数组中的美丽下标 I](https://leetcode.cn/problems/find-beautiful-indices-in-the-given-array-i)【字符串匹配 + 双指针；合并两个模式出现位置】
- [208. 实现 Trie (前缀树)](https://leetcode.cn/problems/implement-trie-prefix-tree)【模式：多叉树；用于高效字符串检索与前缀匹配】
- [211. 添加与搜索单词](https://leetcode.cn/problems/design-add-and-search-words-data-structure)【模式：Trie + DFS；核心：利用递归处理 `.` 通配符的模糊匹配】
- [676. 设计神奇字典](https://leetcode.cn/problems/implement-magic-dictionary)【模式：Trie + DFS；支持模糊匹配】
- [1032. 字符流](https://leetcode.cn/problems/stream-of-characters)【AC 自动机的跨调用状态与后缀匹配】

> 知识点：最长合法子字符串的长度（AC 自动机）【失败指针 + 多模式匹配；原题链接待补充】

### 10. 并查集

模板见[数据结构手册第 10 节](02-数据结构.md#10-并查集)。

- [305. 岛屿数量 II](https://leetcode.cn/problems/number-of-islands-ii)【二维坐标 + 并查集】
- [547. 省份的数量](https://leetcode.cn/problems/number-of-provinces)【并查集或 DFS；统计无向图的连通分量】
- [684. 冗余连接](https://leetcode.cn/problems/redundant-connection)【并查集；首次合并失败的边会在当前图中形成环】
- [721. 账户合并](https://leetcode.cn/problems/accounts-merge)【邮箱映射 + 并查集；将共享邮箱的账户连接起来】

- [765. 情侣牵手](https://leetcode.cn/problems/couples-holding-hands)【并查集统计情侣连通块】

- [947. 移除最多的同行或同列石头](https://leetcode.cn/problems/most-stones-removed-with-same-row-or-column)【行列映射与连通块】

- [959. 由斜杠划分区域](https://leetcode.cn/problems/regions-cut-by-slashes)【每格拆区域并合并】

### 11. 区间查询与统计

模板见[数据结构手册第 11 节](02-数据结构.md#11-区间查询与统计)。

- [995. K 连续位的最小翻转次数](https://leetcode.cn/problems/minimum-number-of-k-consecutive-bit-flips)【差分；记录长度为 `k` 的翻转影响范围】
- [1094. 拼车](https://leetcode.cn/problems/car-pooling)【差分；按站点累计上下车人数】
- [1109. 航班预订统计](https://leetcode.cn/problems/corporate-flight-bookings)【一维差分；区间端点标记后一次还原】
- [2132. 用邮票贴满网格图](https://leetcode.cn/problems/stamping-the-grid)【二维差分】
- [307. Range Sum Query - Mutable](https://leetcode.cn/problems/range-sum-query-mutable)【树状数组；单点更新与区间和查询】
- [218. 天际线问题](https://leetcode.cn/problems/the-skyline-problem)【线段树；区间更新、单点查询】
- [699. 掉落的方块](https://leetcode.cn/problems/falling-squares)【线段树；区间最大值查询与区间更新】
- [2276. 统计区间中的整数数目](https://leetcode.cn/problems/count-integers-in-intervals)【动态开点线段树；区间更新与聚合】
- [2916. 子数组不同元素数目的平方和 II](https://leetcode.cn/problems/subarrays-distinct-element-sum-of-squares-ii)【线段树】
- [3479. 将水果装入篮子 III](https://leetcode.cn/problems/fruits-into-baskets-iii)【线段树；单点更新与区间最大值查询】
- [2132. 用邮票贴满网格图](https://leetcode.cn/problems/stamping-the-grid)【二维前缀和 + 差分】
- [303. 区域和检索 - 数组不可变](https://leetcode.cn/problems/range-sum-query-immutable)【前缀和；`pref[r + 1] - pref[l]` 在 $O(1)$ 时间查询静态区间和】
- [315. 计算右侧小于当前元素的个数](https://leetcode.cn/problems/count-of-smaller-numbers-after-self)【归并排序 + 合并有序时统计右侧小于当前元素的数量】
- [1915. 最美子字符串的数目](https://leetcode.cn/problems/number-of-wonderful-substrings)【状态压缩 + 前缀异或；枚举零或一个奇数频次的掩码差异】
- [2588. 统计美丽子数组数目](https://leetcode.cn/problems/count-the-number-of-beautiful-subarrays)【前缀异或 + 哈希表；相同前缀异或之间的子数组异或和为 $0$】
- [715. Range 模块](https://leetcode.cn/problems/range-module)【半开覆盖区间；增加移除和整段覆盖查询】

- [1505. 最多 K 次交换相邻数位后得到的最小整数](https://leetcode.cn/problems/minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits)【树状数组；维护已删除位置造成的相对偏移】

- [3152. 特殊数组 II](https://leetcode.cn/problems/special-array-ii)【相邻奇偶变化前缀和；将区间合法性化为一次区间和判断】

- [1850. 邻位交换的第 K 个最小妙数](https://leetcode.cn/problems/minimum-adjacent-swaps-to-reach-the-kth-smallest-number)【贪心构造 + 树状数组；逐位选择并计算移动代价】

- [2940. 找到 Alice 和 Bob 可以相遇的建筑](https://leetcode.cn/problems/find-building-where-alice-and-bob-can-meet)【离线查询 + 单调栈/树状结构；按右端点倒序处理候选建筑】

### 12. 组合数据结构设计

模板见[数据结构手册第 12 节](02-数据结构.md#12-组合数据结构设计)。

- [146. LRU 缓存](https://leetcode.cn/problems/lru-cache)【模式：哈希表 + 双向链表；实现 $O(1)$ 的访问与淘汰】
- [460. LFU 缓存](https://leetcode.cn/problems/lfu-cache)【模式：双哈希表 + 频次链表；实现 $O(1)$ 的频率敏感淘汰】
- [146. LRU 缓存](https://leetcode.cn/problems/lru-cache)【模式：哈希表 + 双向链表；实现 $O(1)$ 的访问与淘汰】
- [380. O(1) 时间插入、删除和获取随机元素](https://leetcode.cn/problems/insert-delete-getrandom-o1)【模式：哈希表 + 动态数组；利用数组末尾交换实现 $O(1)$ 删除】
- [460. LFU 缓存](https://leetcode.cn/problems/lfu-cache)【模式：双哈希表 + 频次链表；实现 $O(1)$ 的频率敏感淘汰】
- [705. 设计哈希集合](https://leetcode.cn/problems/design-hashset)【模式：链地址法；处理哈希冲突的基础实现】
- [706. 设计哈希映射](https://leetcode.cn/problems/design-hashmap)【模式：链地址法；KV 存储的基础实现】
- [1206. 设计跳表](https://leetcode.cn/problems/design-skiplist)【分层前驱与重复值删除】

- [381. O(1) 时间插入、删除和获取随机元素 II](https://leetcode.cn/problems/insert-delete-getrandom-o1-duplicates-allowed)【重复元素随机集合；哈希表维护值到多个下标的集合】

- [432. 全 O(1) 的数据结构](https://leetcode.cn/problems/all-oone-data-structure)【频次桶双向链表】

> 模板：手撕线段树（Segment Tree）【二叉树递归；支持区间修改与 $O(\log n)$ 聚合查询】
> 模板：树状数组（Fenwick Tree）【位运算 lowbit；极简实现的区间和维护】
> 模板：跳表（SkipList）【多级索引链表；Redis 核心数据结构，替代平衡树】

首页动手入口继续指向[30 分钟 LRU 练习](02-数据结构.md#lru-缓存面试练习)。

## 3. 数学

按七类数学方法维护完整题单与历史解法，分类名称和顺序与[数学专题复习手册](03-数学.md)一致。

### 1. 基础数论

模板见[数学手册第 1 节](03-数学.md#1-基础数论)。

- [204. 计数质数](https://leetcode.cn/problems/count-primes)【埃氏筛；从质数的平方开始标记合数】
- [263. 丑数](https://leetcode.cn/problems/ugly-number)【质因数分解；反复除去 2、3、5 判断剩余值是否为 1】
- [264. 丑数 II](https://leetcode.cn/problems/ugly-number-ii)【三指针 DP；分别生成乘以 2、3、5 的候选值并去重】
- [172. 阶乘后的零](https://leetcode.cn/problems/factorial-trailing-zeroes)【统计因子 5；答案为 `n/5 + n/25 + ...`】
- [1998. 数组的最大公因数排序](https://leetcode.cn/problems/gcd-sort-of-an-array)【质因数分解 + 并查集；按公共质因数连接可交换元素】
- [2709. 最大公约数遍历](https://leetcode.cn/problems/greatest-common-divisor-traversal)【质因数分解 + 连通性；判断所有元素是否属于同一连通块】
- [204. 计数质数](https://leetcode.cn/problems/count-primes)【筛法的边界是严格小于 `n`。】
- [263. 丑数](https://leetcode.cn/problems/ugly-number)【不断除尽 `2、3、5`。】
- [172. 阶乘后的零](https://leetcode.cn/problems/factorial-trailing-zeroes)【统计因子 `5`。】
- [264. 丑数 II](https://leetcode.cn/problems/ugly-number-ii)【三指针 DP / 多路归并，注意去重。】
- [279. 完全平方数](https://leetcode.cn/problems/perfect-squares)【完全背包；平方数是物品，目标和是容量。】
- [343. 整数拆分](https://leetcode.cn/problems/integer-break)【枚举最后一段，或推导尽量拆成 `3`。】
- [2028. 找出缺失的观测数据](https://leetcode.cn/problems/find-missing-observations)【总和约束，余数均摊。】
- [1998. 数组的最大公因数排序](https://leetcode.cn/problems/gcd-sort-of-an-array)【质因子连接数与位置，使用并查集。】
- [2709. 最大公约数遍历](https://leetcode.cn/problems/greatest-common-divisor-traversal)【按质因子连通；`1` 是特殊断点。】
- [1250. 检查「好数组」](https://leetcode.cn/problems/check-if-it-is-a-good-array)【折叠 GCD】

### 2. 模运算与快速幂

模板见[数学手册第 2 节](03-数学.md#2-模运算与快速幂)。

- [3790. 最小全 1 倍数](../src/leetcode/数学/3790_smallest_all_ones_multiple.cc)【数论与模状态；按余数搜索由 1 构成的最小倍数】
- [50. Pow(x, n)](https://leetcode.cn/problems/powx-n)【二分快速幂；按指数二进制位累乘，注意负数边界】
- [372. 超级次方](https://leetcode.cn/problems/super-pow)【模意义快速幂；按十进制位递推指数并结合欧拉/费马性质】
- [3790. 最小全 1 倍数](https://leetcode.cn/problems/smallest-all-ones-multiple)【余数状态转移 `r = (r * 10 + 1) % k`，无需构造大整数。】
- [50. Pow(x, n)](https://leetcode.cn/problems/powx-n)【负指数和 `INT_MIN`。】
- [372. 超级次方](https://leetcode.cn/problems/super-pow)【指数按十进制数字拆解，`a^(10b+c) = (a^b)^10 * a^c`。】
- [2961. 双模幂运算](https://leetcode.cn/problems/double-modular-exponentiation)【嵌套快速幂。】

### 3. 组合数学与计数

模板见[数学手册第 3 节](03-数学.md#3-组合数学与计数)。

- [2842. 统计一个字符串的 k 子序列美丽值最大的数目](https://leetcode.cn/problems/count-k-subsequences-of-a-string-with-maximum-beauty)【频次排序 + 组合数；处理临界频次的选取方案】
- [3463. 判断操作后字符串中的数字是否相等 II](https://leetcode.cn/problems/check-if-digits-are-equal-in-string-after-operations-ii)【组合数 + 模运算；用二项式系数压缩多轮差分】
- [77. 组合](https://leetcode.cn/problems/combinations)【回溯枚举组合；用 `start` 保证不重复选择】
- [118. 杨辉三角](https://leetcode.cn/problems/pascals-triangle)【组合数递推；每项由上一行相邻两项相加得到】
- [2930. 重新排列后包含指定子字符串的字符串数目](https://leetcode.cn/problems/number-of-strings-which-can-be-rearranged-to-contain-substring)【容斥原理 + 组合计数；统计至少包含目标字符集合的排列数】
- [3154. 到达第 K 级台阶的方案数](https://leetcode.cn/problems/find-number-of-ways-to-reach-the-k-th-stair)【组合数 + 状态计数；按跳跃次数确定可达位置】
- [60. 第 K 个排列](../src/leetcode/搜索/60_permutation_sequence.cc)【阶乘数系统；按分组规模直接定位第 `k` 个排列】
- [3405. 统计恰好有 K 个相等相邻元素的数组数目](https://leetcode.cn/problems/count-the-number-of-arrays-with-k-matching-adjacent-elements)【组合计数；先选择相等相邻位置，再填充不同元素】
- [2842. 统计一个字符串的 k 子序列美丽值最大的数目](https://leetcode.cn/problems/count-k-subsequences-of-a-string-with-maximum-beauty)【频率分组 + 组合数取模。】
- [3463. 判断操作后字符串中的数字是否相等 II](https://leetcode.cn/problems/check-if-digits-are-equal-in-string-after-operations-ii)【组合数取模，模数不是质数时不能套费马逆元。】
- [31. 下一个排列](https://leetcode.cn/problems/next-permutation)【标准字典序模板。】
- [556. 下一个更大元素 III](https://leetcode.cn/problems/next-greater-element-iii)【套用 31，最后检查 32 位溢出。】
- [2930. 重新排列后包含指定子字符串的字符串数目](https://leetcode.cn/problems/number-of-strings-which-can-be-rearranged-to-contain-substring)【补集 / 容斥计数。】
- [2954. 统计感冒序列的数目](https://leetcode.cn/problems/count-the-number-of-infection-sequences)【组合数与分段排列。】
- [3154. 到达第 K 级台阶的方案数](https://leetcode.cn/problems/find-number-of-ways-to-reach-the-k-th-stair)【枚举跳跃次数，组合选择回退位置。】
- [3405. 统计恰好有 K 个相等相邻元素的数组数目](https://leetcode.cn/problems/count-the-number-of-arrays-with-k-matching-adjacent-elements)【选相等边 + 首元素与变化位置取值。】
- [119. 杨辉三角 II](https://leetcode.cn/problems/pascals-triangle-ii)【组合递推的一维倒序更新】

### 4. 数位与数字构造

模板见[数学手册第 4 节](03-数学.md#4-数位与数字构造)。

- [233. 数字 1 的个数](https://leetcode.cn/problems/number-of-digit-one)【数位统计；按当前位、高位和低位分情况计数】
- [12. 整数转罗马数字](../src/leetcode/数学/12_integer_to_roman.cc)【贪心构造；按从大到小的罗马数字单位依次消耗数值】
- [13. 罗马数字转整数](../src/leetcode/数学/13_roman_to_integer.cc)【规则解析；当前符号小于后继符号时执行减法】
- [400. 第 N 位数字](https://leetcode.cn/problems/nth-digit)【数字分组定位；按位数段扣除数量后定位具体数字和数字位】
- [2698. 求一个整数的惩罚数](https://leetcode.cn/problems/find-the-punishment-number-of-an-integer)【数字切分 + DFS；枚举平方数的分段和是否等于原数】
- [2801. 统计范围内的步进数字数目](https://leetcode.cn/problems/count-stepping-numbers-in-range)【数位 DP；状态记录上一位、上界和前导零】
- [3007. 价值和小于等于 K 的最大数字](https://leetcode.cn/problems/maximum-number-that-sum-the-prices-is-less-than-or-equal-to-k)【答案二分 + 数位计数；检查区间内数字价值总和】
- [400. 第 N 位数字](https://leetcode.cn/problems/nth-digit)【先定位位数段，再定位数和数位。】
- [2698. 求一个整数的惩罚数](https://leetcode.cn/problems/find-the-punishment-number-of-an-integer)【枚举 + 切分回溯。】
- [233. 数字 1 的个数](https://leetcode.cn/problems/number-of-digit-one)【按位统计，也可转化为数位 DP。】
- [400. 第 N 位数字](https://leetcode.cn/problems/nth-digit)【按位数区间定位目标数字。】
- [600. 不含连续 1 的非负整数](https://leetcode.cn/problems/non-negative-integers-without-consecutive-ones)【数位 DP + 前一位状态。】
- [902. 最大为 N 的数字组合](https://leetcode.cn/problems/numbers-at-most-n-given-digit-set)【数位 DP + 前导零。】
- [1012. 至少有 1 位重复的数字](https://leetcode.cn/problems/numbers-with-repeated-digits)【数位 DP + 使用数字集合。】
- [2698. 求一个整数的惩罚数](https://leetcode.cn/problems/find-the-punishment-number-of-an-integer)【数字切分 + 回溯。】
- [2801. 统计范围内的步进数字数目](https://leetcode.cn/problems/count-stepping-numbers-in-range)【相邻数位状态 + 数位 DP。】
- [3007. 价值和小于等于 K 的最大数字](https://leetcode.cn/problems/maximum-number-that-sum-the-prices-is-less-than-or-equal-to-k)【数位贡献统计 + 二分/数位构造。】
- [65. 有效数字](https://leetcode.cn/problems/valid-number)【一个字符串包含+-.e判断是否是一个有效的数字】
- [2376. 统计特殊整数](https://leetcode.cn/problems/count-special-integers)【数位 DP；统计各位互不相同的数字】

### 5. 位运算

模板见[数学手册第 5 节](03-数学.md#5-位运算)。

- [190. 颠倒二进制位](https://leetcode.cn/problems/reverse-bits)【逐位处理；循环取出最低位并移入结果】
- [191. 位 1 的个数](https://leetcode.cn/problems/number-of-1-bits)【`x & (x - 1)`；每次消去一个最低位的 1】
- [231. 2 的幂](https://leetcode.cn/problems/power-of-two)【位性质；正数且满足 `x & (x - 1) == 0`】
- [260. 只出现一次的数字 III](https://leetcode.cn/problems/single-number-iii)【异或分组；利用最低不同位将两个答案分开】
- [318. 最大单词长度乘积](https://leetcode.cn/problems/maximum-product-of-word-lengths)【位掩码表示字符集合；通过按位与判断是否有公共字符】
- [421. 数组中两个数的最大异或值](https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array)【二进制 Trie；从高位到低位贪心寻找相反位】
- [201. 数字范围按位与](../src/leetcode/数学/201_bitwise_and_of_numbers_range.cc)【位运算；不断移除右侧不同的低位，保留公共高位前缀】
- [89. 格雷编码](https://leetcode.cn/problems/gray-code)【`i ^ (i >> 1)`。】
- [191. 位 1 的个数](https://leetcode.cn/problems/number-of-1-bits)【Brian Kernighan 循环。】
- [231. 判断一个数是否是 2 的幂](https://leetcode.cn/problems/power-of-two)【仅一个置位位。】
- [371. 两整数之和](https://leetcode.cn/problems/sum-of-two-integers)【`sum = a ^ b`，`carry = (a & b) << 1`。】
- [190. 颠倒二进制位](https://leetcode.cn/problems/reverse-bits)【逐位取最低位并左移累积。】
- [201. 数字范围按位与](https://leetcode.cn/problems/bitwise-and-of-numbers-range)【不断右移找公共前缀。】
- [260. 只出现一次的数字 III](https://leetcode.cn/problems/single-number-iii)【总异或 + `lowbit` 分组。】
- [137. 只出现一次的数字 II](https://leetcode.cn/problems/WGki4K)【逐位计数或有限状态机。】
- [318. 最大单词长度乘积](https://leetcode.cn/problems/maximum-product-of-word-lengths)【字母掩码。】
- [1835. 所有数对按位与结果的异或和](https://leetcode.cn/problems/find-xor-sum-of-all-pairs-bitwise-and)【按位独立，或利用异或分配律。】
- [421. 数组中两个数的最大异或值](https://leetcode.cn/problems/maximum-xor-of-two-numbers-in-an-array)【二进制 Trie / 前缀集合贪心。】
- [2397. 被列覆盖的最多行数](https://leetcode.cn/problems/maximum-rows-covered-by-columns)【子集枚举。】
- [2897. 对数组执行操作使平方和最大](https://leetcode.cn/problems/apply-operations-on-array-to-maximize-sum-of-squares)【按位统计 + 贪心组装。】
- [2939. 最大异或乘积](https://leetcode.cn/problems/maximum-xor-product)【高位贪心与取模。】
- [169. 多数元素](https://leetcode.cn/problems/majority-element)【摩尔投票法；抵消不同元素后，剩余候选即出现次数超过一半的元素】
- [229. 多数元素 II](https://leetcode.cn/problems/majority-element-ii)【摩尔投票法；维护两个候选与计数，再二次验证出现次数超过 `n / 3` 的元素】

### 6. 随机化与概率算法

模板见[数学手册第 6 节](03-数学.md#6-随机化与概率算法)。

- [380. O(1) 时间插入、删除和获取随机元素](https://leetcode.cn/problems/insert-delete-getrandom-o1)【数组 + 哈希表；用交换尾元素实现常数时间删除】
- [381. O(1) 时间插入、删除和获取随机元素 II](https://leetcode.cn/problems/insert-delete-getrandom-o1-duplicates-allowed)【重复元素随机集合；哈希表维护值到多个下标的集合】
- [382. 链表随机节点](https://leetcode.cn/problems/linked-list-random-node)【水塘抽样；遍历时以 `1/i` 概率替换候选节点】
- [384. 打乱数组](https://leetcode.cn/problems/shuffle-an-array)【Fisher–Yates 洗牌；第 `i` 位从未确定区间均匀选择】
- [398. 随机数索引](https://leetcode.cn/problems/random-pick-index)【水塘抽样；只遍历匹配目标的元素并保持等概率】
- [470. 用 Rand7() 实现 Rand10()](https://leetcode.cn/problems/implement-rand10-using-rand7)【拒绝采样；构造足够大的均匀空间后舍弃超出部分】
- [478. 在圆内随机生成点](https://leetcode.cn/problems/generate-random-point-in-a-circle)【几何随机；半径按平方根变换避免点集中在圆心】
- [497. 非重叠矩形中的随机点](https://leetcode.cn/problems/random-point-in-non-overlapping-rectangles)【面积加权；前缀和定位矩形后在矩形内均匀取点】
- [519. 随机翻转矩阵](https://leetcode.cn/problems/random-flip-matrix)【无重复随机抽样；映射已抽位置并用哈希表实现近似 O(1)】
- [528. 按权重随机选择](https://leetcode.cn/problems/random-pick-with-weight)【前缀和 + 二分；在总权重区间内均匀取随机数】
- [710. 黑名单中的随机数](https://leetcode.cn/problems/random-pick-with-blacklist)【黑名单映射；将抽样前部区间中的黑名单位置映射到尾部合法位置】
- [380. O(1) 时间插入、删除和获取随机元素](https://leetcode.cn/problems/insert-delete-getrandom-o1)【哈希表 + 动态数组，均摊 `O(1)` 随机取值。】
- [381. O(1) 时间插入、删除和获取随机元素 II](https://leetcode.cn/problems/insert-delete-getrandom-o1-duplicates-allowed)【允许重复元素的随机集合。】
- [382. 链表随机节点](https://leetcode.cn/problems/linked-list-random-node)【未知长度链表上的水塘抽样。】
- [470. 用 Rand7() 实现 Rand10()](https://leetcode.cn/problems/implement-rand10-using-rand7)【拒绝采样。】
- [398. 随机数索引](https://leetcode.cn/problems/random-pick-index)【大小为 1 的水塘抽样。】
- [384. 打乱数组](https://leetcode.cn/problems/shuffle-an-array)【Fisher–Yates；`reset` 不应返回被打乱后的数组。】
- [478. 在圆内随机生成点](https://leetcode.cn/problems/generate-random-point-in-a-circle)【几何均匀采样，半径需要使用平方根变换。】
- [497. 非重叠矩形中的随机点](https://leetcode.cn/problems/random-point-in-non-overlapping-rectangles)【按矩形面积加权随机。】
- [519. 随机翻转矩阵](https://leetcode.cn/problems/random-flip-matrix)【随机抽样且不重复。】
- [528. 按权重随机选择](https://leetcode.cn/problems/random-pick-with-weight)【前缀和 + 二分定位权重区间。】
- [710. 黑名单中的随机数](https://leetcode.cn/problems/random-pick-with-blacklist)【将黑名单位置映射到合法位置。】
- [215. 数组中的第 K 个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array)【随机 pivot 的 Quickselect，平均 `O(n)`。】

### 7. 几何与距离

模板见[数学手册第 7 节](03-数学.md#7-几何与距离)。

- [149. 直线上最多的点数](https://leetcode.cn/problems/max-points-on-a-line)【斜率规范化；用最大公约数统一方向并统计共线点】
- [223. 矩形面积](https://leetcode.cn/problems/rectangle-area)【面积容斥；总面积减去重叠矩形面积】
- [836. 矩形重叠](https://leetcode.cn/problems/rectangle-overlap)【坐标判断；检查两个轴方向的投影是否有正长度交集】
- [3102. 最小化曼哈顿距离](https://leetcode.cn/problems/minimize-manhattan-distances)【坐标变换；利用 `x+y` 与 `x-y` 的极值处理曼哈顿距离】
- [3102. 最小化曼哈顿距离](https://leetcode.cn/problems/minimize-manhattan-distances)【`x+y`、`x-y` 极值。】
- [149. 直线上最多的点数](https://leetcode.cn/problems/max-points-on-a-line)【斜率哈希 + 规范化。】

数位 DP、数字切分、连通性与随机选择题按各自主算法交叉引用。65 使用规则解析，169/229 使用候选抵消；478/497 主归随机化，215 仅将随机 pivot 作为关联解法。

## 4. 搜索

按八类搜索方法维护完整题单，分类名称和顺序与[搜索专题复习手册](04-搜索.md)一致。模板中每类包含适用条件、C++17 实现、复杂度和递进练习。

### 1. 有序查找与边界二分

模板见[搜索手册第 1 节](04-搜索.md#1-有序查找与边界二分)。

- [4. 寻找两个正序数组的中位数](https://leetcode.cn/problems/median-of-two-sorted-arrays)【二分划分；在较短数组上寻找切割点，平衡左右两侧元素数量】
- [34. 在排序数组中查找元素的第一个和最后一个位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array)【两次边界二分；分别查找第一个和最后一个目标位置】
- [74. 搜索二维矩阵](https://leetcode.cn/problems/search-a-2d-matrix)【将矩阵按行展开为一维有序数组后进行二分】
- [704. 二分查找](../src/leetcode/搜索/704_binary_search.cc)【闭区间与半开区间；维护不变量完成有序查找】
- [35. 搜索插入位置](https://leetcode.cn/problems/search-insert-position)【首个不小于目标的位置】
- [240. 搜索二维矩阵 II](https://leetcode.cn/problems/search-a-2d-matrix-ii)【右上角起步的线性搜索】

### 2. 结构二分与答案二分

模板见[搜索手册第 2 节](04-搜索.md#2-结构二分与答案二分)。

- [33. 搜索旋转排序数组](https://leetcode.cn/problems/search-in-rotated-sorted-array)【旋转数组二分；判断一侧有序区间后收缩范围】
- [162. 寻找峰值](https://leetcode.cn/problems/find-peak-element)【局部单调二分；根据相邻元素大小向上坡方向移动】
- [153. 寻找旋转排序数组中的最小值](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array)【比较 `mid` 与右端点；定位旋转点所在的无序区间】
- [154. 寻找旋转排序数组中的最小值 II](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array-ii)【重复元素导致无法判断时收缩右边界】
- [69. x 的平方根](../src/leetcode/数学/69_sqrt_x.cc)【二分查找；在有序答案空间中寻找平方不超过 `x` 的最大整数】
- [81. 搜索旋转排序数组 II](../src/leetcode/基础算法/81_search_in_rotated_sorted_array_ii.cc)【旋转数组二分；重复值导致两端无法判断时收缩边界】
- [1482. 制作 m 束花所需的最少天数](https://leetcode.cn/problems/minimum-number-of-days-to-make-m-bouquets)【二分最小天数；用贪心判断能否组成足够花束】
- [410. 分割数组的最大值](https://leetcode.cn/problems/split-array-largest-sum)【二分答案；贪心检查分段数量是否不超过限制】
- [1901. 寻找峰值 II](https://leetcode.cn/problems/find-a-peak-element-ii)【二维二分】
- [2560. 打家劫舍 IV](https://leetcode.cn/problems/house-robber-iv)【固定能力值后尽早选择不相邻房屋】
- [2812. 找出最安全路径](https://leetcode.cn/problems/find-the-safest-path-in-a-grid)【固定安全系数后判定路径是否可达】
- [3007. 价值和小于等于 K 的最大数字](https://leetcode.cn/problems/maximum-number-that-sum-the-prices-is-less-than-or-equal-to-k)【答案二分 + 数位计数；检查区间内数字价值总和】
- [3134. 找出唯一性数组的中位数](../src/leetcode/搜索/3134_median_of_uniqueness_array.cc)【二分答案 + 滑动窗口；统计不同元素数量不超过阈值的子数组】
- [378. 有序矩阵中第 K 小的元素](../src/leetcode/搜索/378_kth_smallest_in_sorted_matrix.cc)【值域二分或堆；统计矩阵中不大于中值的元素数量】

### 3. 遍历、连通性与逆向搜索

模板见[搜索手册第 3 节](04-搜索.md#3-遍历连通性与逆向搜索)。

- [200. 岛屿数量](https://leetcode.cn/problems/number-of-islands)【网格 BFS/DFS；遍历每个未访问陆地并统计连通分量】
- [130. 被围绕的区域](https://leetcode.cn/problems/surrounded-regions)【逆向搜索；从边界出发标记不会被包围的区域】
- [695. 岛屿的最大面积](https://leetcode.cn/problems/max-area-of-island)【每轮遍历累计陆地数量】
- [417. 太平洋大西洋水流问题](https://leetcode.cn/problems/pacific-atlantic-water-flow)【逆向多源 DFS/BFS；从两侧海岸向高处扩展】

### 4. BFS 与状态空间最短路

模板见[搜索手册第 4 节](04-搜索.md#4-bfs-与状态空间最短路)。

- [127. 单词接龙](https://leetcode.cn/problems/word-ladder)【双向 BFS；用通用状态模式减少邻接状态生成成本】
- [433. 最小基因变化](https://leetcode.cn/problems/minimum-genetic-mutation)【状态图 BFS；每次修改一个字符并按层数求最少变化次数】
- [752. 打开转盘锁](https://leetcode.cn/problems/open-the-lock)【状态空间 BFS；四位密码每次转动一格，避开死亡状态】
- [909. 蛇梯棋](https://leetcode.cn/problems/snakes-and-ladders)【棋盘状态 BFS；将编号映射到坐标并模拟一次掷骰转移】
- [994. 腐烂的橘子](https://leetcode.cn/problems/rotting-oranges)【多源 BFS；所有腐烂橘子同时作为初始层扩散】
- [317. 离建筑物最近的距离](https://leetcode.cn/problems/shortest-distance-from-all-buildings)【重复单源 BFS；从每栋建筑分别搜索，累计距离与可达建筑数】
- [1306. 跳跃游戏 III](https://leetcode.cn/problems/jump-game-iii)【数组状态 BFS/DFS；访问下标并避免重复跳转】
- [1345. 跳跃游戏 IV](https://leetcode.cn/problems/jump-game-iv)【BFS + 值到下标映射；同值下标只扩展一次】
- [1368. 使网格图至少有一条有效路径的最小代价](https://leetcode.cn/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid)【0-1 BFS；免费沿箭头走，改变方向代价为 1】
- [847. 访问所有节点的最短路径](https://leetcode.cn/problems/shortest-path-visiting-all-nodes)【状态压缩 BFS；状态为当前位置与已访问节点集合】
- [1293. 网格中的最短路径](https://leetcode.cn/problems/shortest-path-in-a-grid-with-obstacles-elimination)【BFS 状态含剩余消除次数；按格子去重不足】

- [126. 单词接龙 II](https://leetcode.cn/problems/word-ladder-ii)【所有最短变换序列；BFS 分层记录前驱关系，再 DFS 回溯恢复路径】

### 5. 子集、组合与排列回溯

模板见[搜索手册第 5 节](04-搜索.md#5-子集组合与排列回溯)。

- [17. 电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number)【多叉树回溯；每一位从电话按键映射中选择一个字符】
- [39. 组合总和](https://leetcode.cn/problems/combination-sum)【可重复组合；递归继续从当前下标选择】
- [40. 组合总和 II](https://leetcode.cn/problems/combination-sum-ii)【不可重复组合 + 去重；排序后进行树层去重】
- [46. 全排列](https://leetcode.cn/problems/permutations)【排列回溯；用 `used` 标记当前路径已经使用的元素】
- [47. 全排列 II](https://leetcode.cn/problems/permutations-ii)【重复排列去重；排序后结合 `used` 做树层剪枝】
- [216. 组合总和 III](../src/leetcode/搜索/216_combination_sum_iii.cc)【组合回溯；限制选择数量、目标和并剪枝】
- [77. 组合](https://leetcode.cn/problems/combinations)【回溯枚举组合；用 `start` 保证不重复选择】
- [78. 子集](https://leetcode.cn/problems/subsets)【起点递增，枚举所有选择】
- [90. 子集 II](https://leetcode.cn/problems/subsets-ii)【排序后同层去重】

### 6. 路径、分割与约束满足

模板见[搜索手册第 6 节](04-搜索.md#6-路径分割与约束满足)。

- [22. 括号生成](https://leetcode.cn/problems/generate-parentheses)【约束回溯；左括号不超过 n，右括号数量不能超过左括号】
- [51. N 皇后](https://leetcode.cn/problems/n-queens)【棋盘回溯；用列、主对角线和副对角线快速判断冲突】
- [52. N 皇后 II](https://leetcode.cn/problems/n-queens-ii)【棋盘回溯计数；状态与 N 皇后相同但只累计方案数】
- [79. 单词搜索](https://leetcode.cn/problems/word-search)【网格回溯；原地标记访问位置并在递归结束后恢复】
- [131. 分割回文串](https://leetcode.cn/problems/palindrome-partitioning)【字符串回溯 + 预处理；枚举切分位置并判断子串回文】
- [37. 解数独](https://leetcode.cn/problems/sudoku-solver)【回溯搜索；用行、列、宫约束和位掩码剪枝】
- [2698. 求一个整数的惩罚数](https://leetcode.cn/problems/find-the-punishment-number-of-an-integer)【数字切分 + DFS；枚举平方数的分段和是否等于原数】

### 7. 剪枝、记忆化与折半搜索

模板见[搜索手册第 7 节](04-搜索.md#7-剪枝记忆化与折半搜索)。

- [698. 划分为 k 个相等的子集](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets)【回溯 + 剪枝；按桶分配元素并跳过等价桶状态】
- [2850. 将石头分散到网格图的最少移动次数](https://leetcode.cn/problems/minimum-moves-to-spread-stones-over-grid)【状态压缩 + 回溯；枚举多余石块向空位移动】
- [473. 火柴拼正方形](https://leetcode.cn/problems/matchsticks-to-square)【四个等和桶，跳过对称分支】
- [1755. 最接近目标值的子序列和](https://leetcode.cn/problems/closest-subsequence-sum)【折半子集和加二分匹配】
- [2035. 将数组分成两个数组并最小化数组和的差](https://leetcode.cn/problems/partition-array-into-two-arrays-to-minimize-sum-difference)【折半后按所选数量分组匹配】

### 8. 启发式搜索与迭代加深

模板见[搜索手册第 8 节](04-搜索.md#8-启发式搜索与迭代加深)。

- [773. 滑动谜题](https://leetcode.cn/problems/sliding-puzzle)【BFS 校验 A* 与迭代加深搜索】

> 模板：[4.6 A* 八数码](06-图论.md#46-a-八数码)【曼哈顿距离不计空格；通用可重新打开状态的模板见搜索手册第 8 类】

## 5. 动态规划

按算法分类维护完整题单与历史不同解法记录。状态定义、C++17 模板、复杂度与递进练习见[动态规划复习手册](05-动态规划.md)，分类名称和顺序一致。

> 关联题单：打家劫舍系列包含普通、环形、树形和 DP + 二分【同一决策模型的不同状态空间】
> 关联题单：将三个数组排序【分组/序列 DP；原题单保留的模式记录】
> 关联题单：买卖股票的最大利润系列【状态机 DP；区分交易次数、冷冻期和手续费】
> 关联题单：将一个字符串分割成回文串，最少分割次数【回文预处理 + 区间/前缀 DP】
> 知识点：LCA【树上祖先查询；可用倍增或树链剖分】

### 1. 线性与分段 DP

模板见[动态规划手册第 1 节](05-动态规划.md#1-线性与分段-dp)。

- [45. 跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii)【线性状态；维护到达当前位置的最少跳跃次数】
- [53. 最大子数组和](https://leetcode.cn/problems/maximum-subarray)【Kadane；维护以当前位置结尾的最大子数组和】
- [70. 爬楼梯](https://leetcode.cn/problems/climbing-stairs)【线性递推；当前状态由前两级转移】
- [343. 整数拆分](../src/leetcode/数学/343_integer_break.cc)【线性 DP；枚举最后一次拆分，取各段乘积的最大值】
- [746. 使用最小花费爬楼梯](https://leetcode.cn/problems/min-cost-climbing-stairs)【滚动 DP；到达当前台阶的最小代价】
- [132. 分割回文串 II](../src/leetcode/动态规划/132_palindrome_partitioning_ii.cc)【回文预处理 + 区间 DP；求最少切割次数】
- [3291. 形成目标字符串需要的最少字符串数 I](https://leetcode.cn/problems/minimum-number-of-valid-strings-to-form-target-i)【Trie + 线性 DP；从每个位置转移可匹配的前缀】
- [1340. 跳跃游戏 V](../src/leetcode/动态规划/1340_jump_game_v.cc)【记忆化搜索 + 动态规划；按高度限制枚举可跳位置】
- [45. 跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii)【线性 DP/贪心；维护到达当前位置的最少跳跃次数】
- [53. 最大子数组和](https://leetcode.cn/problems/maximum-subarray)【Kadane；维护以当前位置结尾的最大子数组和】
- [55. 跳跃游戏](https://leetcode.cn/problems/jump-game)【线性可达性；维护当前能够到达的最远位置】
- [70. 爬楼梯](https://leetcode.cn/problems/climbing-stairs)【线性递推；当前状态由前两级转移】
- [152. 乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray)【维护最大值和最小值，应对负数翻转】
- [264. 丑数 II](https://leetcode.cn/problems/ugly-number-ii)【三指针生成丑数并去重】
- [509. 斐波那契数](https://leetcode.cn/problems/fibonacci-number)【滚动数组；只保留前两项】
- [746. 使用最小花费爬楼梯](https://leetcode.cn/problems/min-cost-climbing-stairs)【线性 DP；到达当前台阶的最小花费只依赖前两阶】
- [1043. 分隔数组以得到最大和](https://leetcode.cn/problems/partition-array-for-maximum-sum)【分段 DP；枚举最后一段长度并维护该段最大值】
- [1137. 第 N 个泰波那契数](https://leetcode.cn/problems/n-th-tribonacci-number)【线性 DP；滚动维护前三项】
- [918. 环形子数组的最大和](https://leetcode.cn/problems/maximum-sum-circular-subarray)【Kadane 变形；比较非环形最大和与总和减最小子数组和】
- [1306. 跳跃游戏 III](https://leetcode.cn/problems/jump-game-iii)【图搜索/记忆化；数组位置作为状态】
- [1345. 跳跃游戏 IV](https://leetcode.cn/problems/jump-game-iv)【BFS；按值分组并及时清空已使用的跳转集合】
- [1480. 一维数组的动态和](https://leetcode.cn/problems/running-sum-of-1d-array)【前缀和递推】
- [1997. 访问完所有房间的第一天](https://leetcode.cn/problems/first-day-where-you-have-been-in-all-the-rooms)【线性 DP；根据前一次访问状态转移】
- [2708. 一个小组的最大实力值](https://leetcode.cn/problems/maximum-strength-of-a-group)【维护正负乘积的最大值与最小值】
- [2830. 销售利润最大化](https://leetcode.cn/problems/maximize-the-profit-as-the-salesman)【按结束位置排序的加权区间 DP】
- [3291. 形成目标字符串需要的最少字符串数 I](https://leetcode.cn/problems/minimum-number-of-valid-strings-to-form-target-i)【Trie + 一维线性 DP】
- [3144. 分割字符频率相等的最少子字符串](https://leetcode.cn/problems/minimum-substring-partition-of-equal-character-frequenc)【一维区间枚举 DP】
- [689. 三个无重叠子数组的最大和](https://leetcode.cn/problems/maximum-sum-of-3-non-overlapping-subarrays)【前缀和 + 位置 DP】
- [2597. 美丽子集的数目](https://leetcode.cn/problems/the-number-of-beautiful-subsets)【状态压缩/记忆化；按数值冲突关系进行选择】
- [45. 跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii)【历史记录；按本类状态定义练习】
- [53. 最大子数组和](https://leetcode.cn/problems/maximum-subarray)【Kadane】
- [55. 跳跃游戏](https://leetcode.cn/problems/jump-game)【历史记录；按本类状态定义练习】
- [70. 爬楼梯](https://leetcode.cn/problems/climbing-stairs)【历史记录；按本类状态定义练习】
- [152. 乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray)【维护最大最小值】
- [264. 丑数 II](https://leetcode.cn/problems/ugly-number-ii)【第n个丑数，三指针去重】
- [509. 斐波那契数](https://leetcode.cn/problems/fibonacci-number)【历史记录；按本类状态定义练习】
- [918. 环形子数组的最大和](https://leetcode.cn/problems/maximum-sum-circular-subarray)【max(非环形子数组最大和,total - 非环形子数组最小和】
- [1306. 跳跃游戏 III](https://leetcode.cn/problems/jump-game-iii)【历史记录；按本类状态定义练习】
- [1345. 跳跃游戏 IV](https://leetcode.cn/problems/jump-game-iv)【历史记录；按本类状态定义练习】
- [1480. 一维数组的动态和](https://leetcode.cn/problems/running-sum-of-1d-array)【历史记录；按本类状态定义练习】
- [1997. 访问完所有房间的第一天](https://leetcode.cn/problems/first-day-where-you-have-been-in-all-the-rooms)【历史记录；按本类状态定义练习】
- [2708. 一个小组的最大实力值](https://leetcode.cn/problems/maximum-strength-of-a-group)【历史记录；按本类状态定义练习】
- [2830. 销售利润最大化](https://leetcode.cn/problems/maximize-the-profit-as-the-salesman)【历史记录；按本类状态定义练习】
- [3291. 形成目标字符串需要的最少字符串数 I](https://leetcode.cn/problems/minimum-number-of-valid-strings-to-form-target-i)【字典树+一维线性DP，向后更新】
- [3144. 分割字符频率相等的最少子字符串](https://leetcode.cn/problems/minimum-substring-partition-of-equal-character-frequenc)【一维，O(n^2),和之前的每个状态都有关系】
- [689. 三个无重叠子数组的最大和](https://leetcode.cn/problems/maximum-sum-of-3-non-overlapping-subarrays)【回溯DP的过程】
- [2597. 美丽子集的数目](https://leetcode.cn/problems/the-number-of-beautiful-subsets)【历史记录；按本类状态定义练习】
- [2707. 字符串中的额外字符](https://leetcode.cn/problems/extra-characters-in-a-string)【历史记录；按本类状态定义练习】
- [2896. 执行操作使两个字符串相等](https://leetcode.cn/problems/apply-operations-to-make-two-strings-equal)【历史记录；按本类状态定义练习】
- [3154. 到达第 K 级台阶的方案数](https://leetcode.cn/problems/find-number-of-ways-to-reach-the-k-th-stair)【历史记录；按本类状态定义练习】
- [3154. 到达第 K 级台阶的方案数](https://leetcode.cn/problems/find-number-of-ways-to-reach-the-k-th-stair)【历史记录；(转移方程[0,i-1]以及i+1有关，不方便迭代，状态稀疏，logk * logk, 使用哈希表 + mask 方式做状态压缩)】

### 2. 状态机 DP

模板见[动态规划手册第 2 节](05-动态规划.md#2-状态机-dp)。

- [198. 打家劫舍](https://leetcode.cn/problems/house-robber)【状态机；当前房屋在“偷/不偷”之间选择】
- [121. 买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock)【一次交易；维护历史最低买入价与最大收益】
- [122. 买卖股票的最佳时机 II](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii)【无限次交易；累加所有正向价格差】
- [123. 买卖股票的最佳时机 III](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iii)【最多两次交易；状态机或四状态 DP】
- [188. 买卖股票的最佳时机 IV](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iv)【最多 `k` 次交易；压缩交易状态并处理大 `k`】
- [309. 买卖股票的最佳时机含冷冻期](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-with-cooldown)【状态机 DP；持有、卖出、冷冻期分别建模】
- [714. 买卖股票的最佳时机含手续费](../src/leetcode/动态规划/714_best_time_to_buy_and_sell_stock_with_transaction_fee.cc)【状态 DP；比较持有和不持有股票的收益】
- [198. 打家劫舍](https://leetcode.cn/problems/house-robber)【状态机 DP；当前房屋选择偷或不偷】
- [213. 打家劫舍 II](https://leetcode.cn/problems/house-robber-ii)【环形拆成两个线性区间分别求解】
- [552. 学生出勤记录 II](https://leetcode.cn/problems/student-attendance-record-ii)【三维状态 DP】
- [2560. 打家劫舍 IV](https://leetcode.cn/problems/house-robber-iv)【贪心 + 二分答案】
- [198. 打家劫舍](https://leetcode.cn/problems/house-robber)【DP[i][2]】
- [213. 打家劫舍 II](https://leetcode.cn/problems/PzWKhm)【环形拆成两个普通的数组，max(f(0,n-2),f(1,n-1)】
- [552. 学生出勤记录 II](https://leetcode.cn/problems/student-attendance-record-ii)【三维】
- [2560. 打家劫舍 IV](https://leetcode.cn/problems/house-robber-iv)【贪心+二分答案】

- [2826. 将三个组排序](https://leetcode.cn/problems/sorting-three-groups)【历史题名“将三个数组的排序”；状态机维护前缀调整为 1/2/3 组的最少修改次数】

### 3. 网格与多维位置 DP

模板见[动态规划手册第 3 节](05-动态规划.md#3-网格与多维位置-dp)。

- [120. 三角形最小路径和](https://leetcode.cn/problems/triangle)【自底向上滚动 DP】
- [221. 最大正方形](https://leetcode.cn/problems/maximal-square)【二维 DP；维护以当前位置为右下角的最大正方形边长】
- [3148. 矩阵中的最大得分](https://leetcode.cn/problems/maximum-difference-score-in-a-grid)【网格 DP；维护后续区域的最优值】
- [120. 三角形最小路径和](https://leetcode.cn/problems/triangle)【历史记录；按本类状态定义练习】
- [221. 最大正方形](https://leetcode.cn/problems/maximal-square)【历史记录；按本类状态定义练习】
- [3148. 矩阵中的最大得分](https://leetcode.cn/problems/maximum-difference-score-in-a-grid)【历史记录；按本类状态定义练习】
- [62. 不同路径](https://leetcode.cn/problems/unique-paths)【路径计数 DP；`dp[i][j] = dp[i-1][j] + dp[i][j-1]`】
- [63. 不同路径 II](https://leetcode.cn/problems/unique-paths-ii)【障碍物置零；注意起点和首行/首列初始化】
- [64. 最小路径和](https://leetcode.cn/problems/minimum-path-sum)【最值 DP；由上方、左方的最小代价转移】

- [931. 下降路径最小和](https://leetcode.cn/problems/minimum-falling-path-sum)【三方向转移；处理左右越界】

- [1289. 下降路径最小和 II](https://leetcode.cn/problems/minimum-falling-path-sum-ii)【维护上一行最小值和次小值，避免枚举整行】

### 4. 背包 DP

模板见[动态规划手册第 4 节](05-动态规划.md#4-背包-dp)。

- [139. 单词拆分](https://leetcode.cn/problems/word-break)【完全背包式可达性；判断前缀能否由字典单词拼出】
- [322. 零钱兑换](https://leetcode.cn/problems/coin-change)【完全背包最值；求凑成金额的最少硬币数】
- [416. 分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum)【0/1 背包可达性；目标容量为总和的一半】
- [474. 一和零](https://leetcode.cn/problems/ones-and-zeroes)【二维 0/1 背包；同时限制 0 和 1 的数量】
- [494. 目标和](https://leetcode.cn/problems/target-sum)【0/1 背包计数；将正负号选择转为目标和】
- [518. 零钱兑换 II](https://leetcode.cn/problems/coin-change-ii)【完全背包组合计数；物品放在外层避免排列重复】
- [377. 组合总和 Ⅳ](../src/leetcode/搜索/377_combination_sum_iv.cc)【完全背包；区分组合与排列的遍历顺序】
- [879. 盈利计划](https://leetcode.cn/problems/profitable-schemes)【二维 0/1 计数；人数和利润共同构成状态】
- [2915. 和为目标值的最长子序列的长度](https://leetcode.cn/problems/length-of-the-longest-subsequence-that-sums-to-target)【0/1 背包；恰好装满并最大化长度】
- [416. 分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum)【0/1 背包可达性】
- [494. 目标和](https://leetcode.cn/problems/target-sum)【转化为子集和计数】
- [1049. 最后一块石头的重量 II](https://leetcode.cn/problems/last-stone-weight-ii)【分组后尽量接近的 0/1 背包】
- [322. 零钱兑换](https://leetcode.cn/problems/coin-change)【完全背包最小值】
- [518. 零钱兑换 II](https://leetcode.cn/problems/coin-change-ii)【完全背包组合计数】
- [279. 完全平方数](https://leetcode.cn/problems/perfect-squares)【完全背包最小值】
- [139. 单词拆分](https://leetcode.cn/problems/word-break)【完全背包式可达性】
- [1449. 数位成本和为目标值的最大数字](https://leetcode.cn/problems/form-largest-integer-with-digits-that-add-up-to-target)【先最大化位数，再恢复字典序】
- [2585. 获得分数的方法数](https://leetcode.cn/problems/number-of-ways-to-earn-points)【分组背包计数】
- [1155. 掷骰子等于目标和的方法数](https://leetcode.cn/problems/number-of-dice-rolls-with-target-sum)【分组背包计数】
- [2218. 从栈中取出 K 个硬币的最大面值和](https://leetcode.cn/problems/maximum-value-of-k-coins-from-piles)【分组背包；组内取前缀】
- [4040. 构造子集和的最少操作次数 I](https://leetcode.cn/problems/minimum-operations-to-form-subset-sum-i)【分组背包/最小代价】
- [4041. 构造子集和的最少操作次数 II](https://leetcode.cn/problems/minimum-operations-to-form-subset-sum-ii)【组内状态转移 + 恰好装满 DP】
- [474. 一和零](https://leetcode.cn/problems/ones-and-zeroes)【二维 0/1 背包】
- [879. 盈利计划](https://leetcode.cn/problems/profitable-schemes)【人数和利润共同构成状态】
- [2742. 给墙壁刷油漆](https://leetcode.cn/problems/painting-the-walls)【状态优化背包；将付费工人的时间覆盖转化为容量】
- [2915. 和为目标值的最长子序列的长度](https://leetcode.cn/problems/length-of-the-longest-subsequence-that-sums-to-target)【历史记录；按本类状态定义练习】
- [416. 分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum)【可达性；判断是否能恰好凑出总和的一半】
- [494. 目标和](https://leetcode.cn/problems/target-sum)【计数；转化为选择部分元素恰好组成指定和】
- [1049. 最后一块石头的重量 II](https://leetcode.cn/problems/last-stone-weight-ii)【最值；将石头分成两组，使两组总和尽量接近】
- [2915. 和为目标值的最长子序列的长度](https://leetcode.cn/problems/length-of-the-longest-subsequence-that-sums-to-target)【恰好装满；最大化选择的元素数量】
- [322. 零钱兑换](https://leetcode.cn/problems/coin-change)【最小代价；凑成金额所需的最少硬币数】
- [518. 零钱兑换 II](https://leetcode.cn/problems/coin-change-ii)【组合计数；物品在外层，避免重复统计排列】
- [279. 完全平方数](https://leetcode.cn/problems/perfect-squares)【最小代价；平方数可重复使用】
- [139. 单词拆分](https://leetcode.cn/problems/word-break)【可达性；字典单词可以重复使用】
- [1449. 数位成本和为目标值的最大数字](https://leetcode.cn/problems/form-largest-integer-with-digits-that-add-up-to-target)【先最大化位数，再恢复字典序最大的答案】
- [2585. 获得分数的方法数](https://leetcode.cn/problems/number-of-ways-to-earn-points)【计数；每种题目有固定数量上限】
- [1155. 掷骰子等于目标和的方法数](https://leetcode.cn/problems/number-of-dice-rolls-with-target-sum)【每个骰子是一组，每组选择一个点数】
- [2218. 从栈中取出 K 个硬币的最大面值和](https://leetcode.cn/problems/maximum-value-of-k-coins-from-piles)【每个栈是一组，组内选项是取前 `0..size` 枚硬币】
- [4040. 构造子集和的最少操作次数 I](https://leetcode.cn/problems/minimum-operations-to-form-subset-sum-i)【每个元素是一组，可达值是互斥选项，代价为操作次数】
- [4041. 构造子集和的最少操作次数 II](https://leetcode.cn/problems/minimum-operations-to-form-subset-sum-ii)【组内可达值形如 `(x >> d) << k`，再做恰好装满的最小代价 DP】
- [474. 一和零](https://leetcode.cn/problems/ones-and-zeroes)【二维 0/1 背包；容量分别是可使用的 `0` 和 `1` 的数量】
- [2742. 给墙壁刷油漆，状态优化](https://leetcode.cn/problems/painting-the-walls)【历史记录；按本类状态定义练习】

### 5. 子序列 DP

模板见[动态规划手册第 5 节](05-动态规划.md#5-子序列-dp)。

- [300. 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence)【序列 DP；也可用贪心 + 二分优化到 `O(n log n)`】
- [334. 递增的三元子序列](../src/leetcode/动态规划/334_increasing_triplet_subsequence.cc)【贪心维护最小和次小值；出现更大的第三个值即可构成递增三元组】
- [1671. 得到山形数组的最少删除次数](https://leetcode.cn/problems/minimum-number-of-removals-to-make-mountain-array)【左右 LIS；保留一个先增后减的最长子序列】
- [354. 俄罗斯套娃信封问题](https://leetcode.cn/problems/russian-doll-envelopes)【排序 + LIS；宽度升序、相同宽度高度降序】
- [673. 最长递增子序列的个数](https://leetcode.cn/problems/number-of-longest-increasing-subsequence)【长度 DP + 方案计数】
- [300. 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence)【序列 DP，也可用贪心 + 二分优化】
- [354. 俄罗斯套娃信封问题](https://leetcode.cn/problems/russian-doll-envelopes)【排序 + LIS；宽升序、相同宽度高度降序】
- [673. 最长递增子序列的个数](https://leetcode.cn/problems/number-of-longest-increasing-subsequence)【长度 DP + 方案计数】
- [300. 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence)【LIS；维护前驱或牌堆顶部】
- [2901. 最长相邻不相等子序列 II](https://leetcode.cn/problems/longest-unequal-adjacent-groups-subsequence-ii)【带约束的序列 DP】
- [646. 最长数对链](https://leetcode.cn/problems/maximum-length-of-pair-chain)【排序 + 贪心/DP；按尾端选择尽早结束的数对】
- [3098. 求出所有子序列的能量和](https://leetcode.cn/problems/find-the-sum-of-subsequence-powers)【子序列状态 DP】
- [300. 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence)【O(n^2)的DP】
- [354. 俄罗斯套娃信封问题](https://leetcode.cn/problems/russian-doll-envelopes)【排序 + LIS；宽升序、高降序后对高度求最长递增子序列】
- [673. 最长递增子序列的个数](https://leetcode.cn/problems/number-of-longest-increasing-subsequence)【DP 计数；同步维护以每个位置结尾的最长长度和方案数】
- [300. 最长上升子序列问题 LIS](https://leetcode.cn/problems/longest-increasing-subsequence)【历史记录；按本类状态定义练习】
- [2901. 最长相邻不相等子序列 II](https://leetcode.cn/problems/longest-unequal-adjacent-groups-subsequence-ii)【历史记录；按本类状态定义练习】
- [3098. 求出所有子序列的能量和](https://leetcode.cn/problems/find-the-sum-of-subsequence-powers)【历史记录；按本类状态定义练习】

### 6. 双序列与字符串匹配 DP

模板见[动态规划手册第 6 节](05-动态规划.md#6-双序列与字符串匹配-dp)。

- [72. 编辑距离](https://leetcode.cn/problems/edit-distance)【双序列 DP；插入、删除、替换对应三种转移】
- [1143. 最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence)【LCS；相等时取对角线，否则取上/左最大值】
- [583. 两个字符串的删除操作](https://leetcode.cn/problems/delete-operation-for-two-strings)【LCS 变形；长度减去公共子序列贡献】
- [1035. 不相交的线](https://leetcode.cn/problems/uncrossed-lines)【数组版 LCS；匹配元素不能交叉】
- [10. 正则表达式匹配](https://leetcode.cn/problems/regular-expression-matching)【记忆化搜索；状态为字符串位置和模式位置】
- [44. 通配符匹配](https://leetcode.cn/problems/wildcard-matching)【记忆化搜索/贪心；处理 `*` 的匹配范围】
- [1143. 最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence)【LCS；相等时取对角线，否则取上/左最大值】
- [72. 编辑距离](https://leetcode.cn/problems/edit-distance)【双序列 DP；插入、删除、替换对应三种转移】
- [115. 不同的子序列](https://leetcode.cn/problems/distinct-subsequences)【双序列计数 DP】
- [583. 两个字符串的删除操作](https://leetcode.cn/problems/delete-operation-for-two-strings)【LCS 变形；长度减去公共子序列贡献】
- [1035. 不相交的线](https://leetcode.cn/problems/uncrossed-lines)【数组版 LCS】
- [10. 正则表达式匹配](https://leetcode.cn/problems/regular-expression-matching)【记忆化搜索；处理 `*` 的匹配范围】
- [44. 通配符匹配](https://leetcode.cn/problems/wildcard-matching)【记忆化搜索/贪心；处理 `*`】
- [1143. 最长公共子序列（LCS）](https://leetcode.cn/problems/longest-common-subsequence)【历史记录；按本类状态定义练习】
- [72. 编辑距离](https://leetcode.cn/problems/edit-distance)【历史记录；按本类状态定义练习】
- [583. 两个字符串的删除操作](https://leetcode.cn/problems/delete-operation-for-two-strings)【LCS DP；最少删除数由两串长度减去两倍最长公共子序列得到】
- [1035. 不相交的线](https://leetcode.cn/problems/uncrossed-lines)【LCS DP；数组元素匹配等价于最长公共子序列】
- [10. 正则表达式匹配](https://leetcode.cn/problems/regular-expression-matching)【记忆化搜索，*如何处理】

### 7. 区间 DP

模板见[动态规划手册第 7 节](05-动态规划.md#7-区间-dp)。

- [5. 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring)【区间/序列 DP；由短区间判断长区间】
- [312. 戳气球](https://leetcode.cn/problems/burst-balloons)【区间 DP；枚举区间内最后被戳破的气球】
- [375. 猜数字大小 II](https://leetcode.cn/problems/guess-number-higher-or-lower-ii)【区间最坏代价 DP；枚举第一次猜测位置】
- [516. 最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence)【区间 DP；两端相等时向内转移】
- [5. 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring)【区间 DP/中心扩展】
- [516. 最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence)【区间 DP；两端相等时向内转移】
- [312. 戳气球](https://leetcode.cn/problems/burst-balloons)【区间 DP；枚举最后被戳破的气球】
- [375. 猜数字大小 II](https://leetcode.cn/problems/guess-number-higher-or-lower-ii)【区间最坏代价 DP】
- [2811. 判断是否能拆分数组](https://leetcode.cn/problems/check-if-it-is-possible-to-split-array)【区间递推/记忆化；判断区间能否继续拆分】
- [5. 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring)【历史记录；按本类状态定义练习】
- [516. 最长回文子序列](https://leetcode.cn/problems/longest-palindromic-subsequence)【历史记录；按本类状态定义练习】
- [312. 戳气球](https://leetcode.cn/problems/burst-balloons)【历史记录；按本类状态定义练习】
- [375. 猜数字大小 II](https://leetcode.cn/problems/guess-number-higher-or-lower-ii)【历史记录；按本类状态定义练习】
- [2811. 判断是否能拆分数组](https://leetcode.cn/problems/check-if-it-is-possible-to-split-array)【历史记录；按本类状态定义练习】

### 8. 树形与 DAG DP

模板见[动态规划手册第 8 节](05-动态规划.md#8-树形与-dag-dp)。

- [124. 二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum)【树形 DP；节点向父节点只贡献单侧最大收益】
- [337. 打家劫舍 III](https://leetcode.cn/problems/house-robber-iii)【树上选/不选状态；父子节点不能同时选择】
- [543. 二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree)【后序 DFS；汇总左右子树最大深度】
- [834. 树中距离之和](https://leetcode.cn/problems/sum-of-distances-in-tree)【换根 DP；第一次统计子树，第二次向子节点换根】
- [2246. 相邻字符不同的最长路径](https://leetcode.cn/problems/longest-path-with-different-adjacent-characters)【树形 DP；每个节点保留满足条件的两条最长向下链】
- [2646. 最小化旅行的价格总和](https://leetcode.cn/problems/minimize-the-total-price-of-the-trips)【树上差分 + 树形 DP；统计节点经过次数后做选/不选】
- [337. 打家劫舍 III](https://leetcode.cn/problems/house-robber-iii)【树形 DP；父子节点不能同时被选】
- [894. 所有可能的真二叉树](https://leetcode.cn/problems/all-possible-full-binary-trees)【区间/树形递归 DP】
- [2646. 最小化旅行的价格总和](https://leetcode.cn/problems/minimize-the-total-price-of-the-trips)【树上差分 + 树形 DP】
- [2920. 收集所有金币可获得的最大积分](https://leetcode.cn/problems/maximum-points-after-collecting-coins-from-all-nodes)【树形 DP】
- [2925. 在树上执行操作以后得到的最大分数](https://leetcode.cn/problems/maximum-score-after-applying-operations-on-a-tree)【树形 DP】
- [3203. 合并两棵树后的最小直径](https://leetcode.cn/problems/find-minimum-diameter-after-merging-two-trees)【树的直径与贪心】
- [124. 二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum)【树形 DP；节点向父节点只贡献单侧最大收益】
- [543. 二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree)【后序 DFS 汇总左右子树深度】
- [687. 最长同值路径](https://leetcode.cn/problems/longest-univalue-path)【树形 DP；维护向下的同值链】
- [2246. 相邻字符不同的最长路径](https://leetcode.cn/problems/longest-path-with-different-adjacent-characters)【树形 DP；保留两条最长合法向下链】
- [834. 树中距离之和](https://leetcode.cn/problems/sum-of-distances-in-tree)【换根 DP】
- [2581. 统计可能的树根数目](https://leetcode.cn/problems/count-number-of-possible-root-nodes)【换根 DP + 计数】
- [2858. 可以到达每一个节点的最少边反转次数](https://leetcode.cn/problems/minimum-edge-reversals-so-every-node-is-reachable)【换根 DP】
- [3241. 标记所有节点需要的时间](https://leetcode.cn/problems/time-taken-to-mark-all-nodes)【树形 DP】
- [337. 打家劫舍 III](https://leetcode.cn/problems/house-robber-iii)【二叉树父子节点不同同时被偷】
- [337. 打家劫舍 III](https://leetcode.cn/problems/house-robber-iii)【历史记录；按本类状态定义练习】
- [894. 所有可能的真二叉树](https://leetcode.cn/problems/all-possible-full-binary-trees)【历史记录；按本类状态定义练习】
- [2646. 最小化旅行的价格总和](https://leetcode.cn/problems/minimize-the-total-price-of-the-trips)【历史记录；按本类状态定义练习】
- [2920. 收集所有金币可获得的最大积分](https://leetcode.cn/problems/maximum-points-after-collecting-coins-from-all-nodes)【历史记录；按本类状态定义练习】
- [2925. 在树上执行操作以后得到的最大分数](https://leetcode.cn/problems/maximum-score-after-applying-operations-on-a-tree)【历史记录；按本类状态定义练习】
- [3203. 合并两棵树后的最小直径](https://leetcode.cn/problems/find-minimum-diameter-after-merging-two-trees)【历史记录；按本类状态定义练习】
- [124. 二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum)【历史记录；按本类状态定义练习】
- [543. 二叉树的直径](https://leetcode.cn/problems/diameter-of-binary-tree)【历史记录；按本类状态定义练习】
- [687. 最长同值路径](https://leetcode.cn/problems/longest-univalue-path)【历史记录；按本类状态定义练习】
- [2246. 相邻字符不同的最长路径](https://leetcode.cn/problems/longest-path-with-different-adjacent-characters)【历史记录；按本类状态定义练习】
- [834. 树中距离之和](https://leetcode.cn/problems/sum-of-distances-in-tree)【历史记录；按本类状态定义练习】
- [2581. 统计可能的树根数目](https://leetcode.cn/problems/count-number-of-possible-root-nodes)【历史记录；按本类状态定义练习】
- [2858. 可以到达每一个节点的最少边反转次数](https://leetcode.cn/problems/minimum-edge-reversals-so-every-node-is-reachable)【历史记录；按本类状态定义练习】
- [3241. 标记所有节点需要的时间](https://leetcode.cn/problems/time-taken-to-mark-all-nodes)【历史记录；按本类状态定义练习】
- [2003. 每棵子树内缺失的最小基因值](https://leetcode.cn/problems/smallest-missing-genetic-value-in-each-subtree)【历史记录；按本类状态定义练习】
- [329. 矩阵中的最长递增路径](https://leetcode.cn/problems/longest-increasing-path-in-a-matrix)【记忆化 DFS / 拓扑分层；严格递增保证无环】

### 9. 状态压缩 DP

模板见[动态规划手册第 9 节](05-动态规划.md#9-状态压缩-dp)。

- [698. 划分为 k 个相等的子集](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets)【状态压缩/回溯；把元素分配到等和桶中】
- [526. 优美的排列](https://leetcode.cn/problems/beautiful-arrangement)【位掩码回溯/DP；记录已经使用的数字集合】
- [638. 大礼包](https://leetcode.cn/problems/shopping-offers)【状态压缩记忆化；状态表示各类商品剩余需求】
- [847. 访问所有节点的最短路径](https://leetcode.cn/problems/shortest-path-visiting-all-nodes)【状态压缩 BFS；状态为当前位置与已访问节点集合】
- [996. 正方形数组的数目](https://leetcode.cn/problems/number-of-squareful-arrays)【状态压缩排列 DP；按相邻平方关系转移】
- [2741. 特别的排列](https://leetcode.cn/problems/special-permutations)【位掩码排列 DP；记录最后一个元素和已用集合】
- [526. 优美的排列](https://leetcode.cn/problems/beautiful-arrangement)【位掩码回溯/DP】
- [638. 大礼包](https://leetcode.cn/problems/shopping-offers)【状态压缩记忆化】
- [691. 贴纸拼词](https://leetcode.cn/problems/stickers-to-spell-word)【状态压缩记忆化搜索】
- [698. 划分为 k 个相等的子集](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets)【状态压缩/回溯】
- [2741. 特别的排列](https://leetcode.cn/problems/special-permutations)【位掩码排列 DP】
- [526. 优美的排列](https://leetcode.cn/problems/beautiful-arrangement)【历史记录；按本类状态定义练习】
- [638. 大礼包](https://leetcode.cn/problems/shopping-offers)【历史记录；按本类状态定义练习】
- [691. 贴纸拼词](https://leetcode.cn/problems/stickers-to-spell-word)【历史记录；按本类状态定义练习】
- [2741. 特别的排列](https://leetcode.cn/problems/special-permutations)【历史记录；按本类状态定义练习】
- [996. 正方形数组的数目，预处理/重复数字全排列](https://leetcode.cn/problems/number-of-squareful-arrays)【历史记录；按本类状态定义练习】
- [2741. 特别的排列，全排列/剪枝](https://leetcode.cn/problems/special-permutations)【历史记录；按本类状态定义练习】

### 10. 数位 DP

模板见[动态规划手册第 10 节](05-动态规划.md#10-数位-dp)。

- [233. 数字 1 的个数](https://leetcode.cn/problems/number-of-digit-one)【数位统计；按高位、当前位、低位分情况】
- [600. 不含连续 1 的非负整数](https://leetcode.cn/problems/non-negative-integers-without-consecutive-ones)【数位 DP；记录上一位是否为 1】
- [902. 最大为 N 的数字组合](https://leetcode.cn/problems/numbers-at-most-n-given-digit-set)【数位 DP；处理上界和前导零】
- [1012. 至少有 1 位重复的数字](https://leetcode.cn/problems/numbers-with-repeated-digits)【数位 DP + 位掩码；记录已使用数字】
- [2376. 统计特殊整数](https://leetcode.cn/problems/count-special-integers)【数位 DP；统计各位互不相同的数字】
- [2801. 统计范围内的步进数字数目](https://leetcode.cn/problems/count-stepping-numbers-in-range)【数位 DP；记录前一位数字和上界状态】
- [233. 数字 1 的个数](https://leetcode.cn/problems/number-of-digit-one)【数位 DP】
- [600. 不含连续 1 的非负整数](https://leetcode.cn/problems/non-negative-integers-without-consecutive-ones)【数位 DP；记录上一位是否为 1】
- [902. 最大为 N 的数字组合](https://leetcode.cn/problems/numbers-at-most-n-given-digit-set)【数位 DP；处理上界和前导零】
- [1012. 至少有 1 位重复的数字](https://leetcode.cn/problems/numbers-with-repeated-digits)【数位 DP + 位掩码】
- [2376. 统计特殊整数](https://leetcode.cn/problems/count-special-integers)【数位 DP；统计各位互不相同的数字】
- [2719. 统计整数数目](https://leetcode.cn/problems/count-of-integers)【数位 DP】
- [2801. 统计范围内的步进数字数目](https://leetcode.cn/problems/count-stepping-numbers-in-range)【数位 DP；记录前一位数字和上界状态】
- [2827. 范围中美丽整数的数目](https://leetcode.cn/problems/number-of-beautiful-integers-in-the-range)【数位 DP + 奇偶计数】
- [3791. 给定范围内平衡整数的数目](https://leetcode.cn/problems/number-of-balanced-integers-in-a-range)【数位 DP；维护平衡差值】
- [233. 数字 1 的个数](https://leetcode.cn/problems/number-of-digit-one)【记忆化状态为位置、累计 1 的个数、上界标志】
- [600. 二进制不含连续1的非负整数](https://leetcode.cn/problems/non-negative-integers-without-consecutive-ones)【数位DP】
- [902. 最大为 N 的数字组合](https://leetcode.cn/problems/numbers-at-most-n-given-digit-set)【记忆化状态为位置、上界标志、有效数字标志】
- [1012. 至少有 1 位重复的数字](https://leetcode.cn/problems/numbers-with-repeated-digits)【记忆化状态为位置、已用数字集合、上界与有效数字标志】
- [2376. 统计特殊整数](https://leetcode.cn/problems/count-special-integers)【记忆化状态为位置、已用数字集合、上界与有效数字标志】
- [2719. 统计整数数目](https://leetcode.cn/problems/count-of-integers)【历史记录；按本类状态定义练习】
- [2801. 统计范围内的步进数字数目](https://leetcode.cn/problems/count-stepping-numbers-in-range)【记忆化状态为位置、上一位数字、上界与有效数字标志】
- [2827. 范围中美丽整数的数目](https://leetcode.cn/problems/number-of-beautiful-integers-in-the-range)【历史记录；按本类状态定义练习】
- [3791. 给定范围内平衡整数的数目](https://leetcode.cn/problems/number-of-balanced-integers-in-a-range)【记忆化状态含位置、平衡差值、上界与有效数字标志；返回 long long 】

### 11. 博弈 DP

模板见[动态规划手册第 11 节](05-动态规划.md#11-博弈-dp)。

- [877. 石子游戏](https://leetcode.cn/problems/stone-game)【区间博弈 DP；维护当前玩家相对对手的最优差值】
- [1140. 石子游戏 II](https://leetcode.cn/problems/stone-game-ii)【区间 + 状态 DP；状态包含当前位置和可取石子上限】
- [464. 我能赢吗](https://leetcode.cn/problems/can-i-win)【博弈 + 状态压缩；判断当前玩家是否存在必胜选择】
- [486. 预测赢家](https://leetcode.cn/problems/predict-the-winner)【区间博弈 DP；维护当前玩家相对分差】
- [913. 猫和老鼠](https://leetcode.cn/problems/cat-and-mouse)【图上博弈；状态包含双方位置与轮次】
- [3283. 吃掉所有兵需要的最多移动次数](https://leetcode.cn/problems/maximum-number-of-moves-to-kill-all-pawns)【状态压缩博弈；预计算棋盘移动距离后进行最优转移】
- [877. 石子游戏](https://leetcode.cn/problems/stone-game)【区间博弈 DP】
- [1140. 石子游戏 II](https://leetcode.cn/problems/stone-game-ii)【区间 + 状态 DP】
- [464. 我能赢吗](https://leetcode.cn/problems/can-i-win)【博弈 + 状态压缩】
- [486. 预测赢家](https://leetcode.cn/problems/predict-the-winner)【区间博弈 DP】
- [1025. 除数博弈](https://leetcode.cn/problems/divisor-game)【博弈 DP，也可用数学结论】
- [913. 猫和老鼠](https://leetcode.cn/problems/cat-and-mouse)【图上博弈；状态包含双方位置与轮次】
- [1140. 石子游戏 II](https://leetcode.cn/problems/stone-game-ii)【区间状态 DP】
- [1406. 石子游戏 III](https://leetcode.cn/problems/stone-game-iii)【区间博弈 DP】
- [1510. 石子游戏 IV](https://leetcode.cn/problems/stone-game-iv)【完全平方数 + 博弈 DP】
- [1563. 石子游戏 V](https://leetcode.cn/problems/stone-game-v)【区间博弈 DP】
- [1690. 石子游戏 VII](https://leetcode.cn/problems/stone-game-vii)【区间博弈 DP】
- [1872. 石子游戏 VIII](https://leetcode.cn/problems/stone-game-viii)【后缀最优值 + 博弈 DP】
- [3283. 吃掉所有兵需要的最多移动次数](https://leetcode.cn/problems/maximum-number-of-moves-to-kill-all-pawns)【状态压缩博弈】
- [877. 石子游戏](https://leetcode.cn/problems/stone-game)【历史记录；按本类状态定义练习】
- [1140. 石子游戏 II](https://leetcode.cn/problems/stone-game-ii)【历史记录；按本类状态定义练习】
- [3283. 吃掉所有兵需要的最多移动次数](https://leetcode.cn/problems/maximum-number-of-moves-to-kill-all-pawns)【历史记录；按本类状态定义练习】

### 12. DP 转移优化与快速递推

模板见[动态规划手册第 12 节](05-动态规划.md#12-dp-转移优化与快速递推)。

- [887. 鸡蛋掉落](https://leetcode.cn/problems/super-egg-drop)【状态优化 DP；按操作次数计算可覆盖楼层数】
- [1483. 树节点的第 K 个祖先](https://leetcode.cn/problems/kth-ancestor-of-a-tree-node)【倍增；预处理 `2^j` 级祖先】
- [2407. 最长递增子序列 II](https://leetcode.cn/problems/longest-increasing-subsequence-ii)【线段树优化 DP；查询值域区间最大长度】
- [2713. 矩阵中严格递增的单元格数](https://leetcode.cn/problems/maximum-strictly-increasing-cells-in-a-matrix)【按值排序 + 行列状态维护】
- [2836. 在传球游戏中最大化函数值](https://leetcode.cn/problems/maximize-value-of-function-in-a-ball-pfassing-game)【倍增跳转；同时维护跳转后的累计贡献】
- [2926. 平衡子序列的最大和](https://leetcode.cn/problems/maximum-balanced-subsequence-sum)【离散化 + 树状数组/线段树维护前缀最大值】
- [2851. 字符串 K 次转换等于目标串的方案数量](https://leetcode.cn/problems/string-transformation)【KMP/循环结构 + 矩阵快速幂；快速计算多次转移】
- [3251. 单调数组对的数目 II](https://leetcode.cn/problems/find-the-count-of-monotonic-pairs-ii)【按结尾值维护前缀方案数】
- [3130. 找出所有稳定的二进制数组 II](https://leetcode.cn/problems/find-all-possible-stable-binary-arrays-ii)【以 0 或 1 结尾的方案数 DP】
- [887. 鸡蛋掉落](https://leetcode.cn/problems/super-egg-drop)【按操作次数计算覆盖楼层数】
- [2407. 最长递增子序列 II](https://leetcode.cn/problems/longest-increasing-subsequence-ii)【线段树优化，区间最大值】
- [2713. 矩阵中严格递增的单元格数](https://leetcode.cn/problems/maximum-strictly-increasing-cells-in-a-matrix)【按值排序 + 行列状态维护】
- [2926. 平衡子序列的最大和](https://leetcode.cn/problems/maximum-balanced-subsequence-sum)【离散化 + 树状数组/线段树】
- [1483. 树节点的第 K 个祖先](https://leetcode.cn/problems/kth-ancestor-of-a-tree-node)【倍增；预处理 `2^j` 级祖先】
- [2836. 在传球游戏中最大化函数值](https://leetcode.cn/problems/maximize-value-of-function-in-a-ball-passing-game)【倍增跳转 + 累计贡献】
- [2846. 边权重均等查询](https://leetcode.cn/problems/minimum-edge-weight-equilibrium-queries-in-a-tree)【LCA + 路径频次统计】
- [2851. 字符串 K 次转换等于目标串的方案数量](https://leetcode.cn/problems/string-transformation)【KMP/循环结构 + 矩阵快速幂】
- [3129. 找出所有稳定的二进制数组 I](https://leetcode.cn/problems/find-all-possible-stable-binary-arrays-i)【二维计数 DP；限制连续相同元素长度】
- [3251. 单调数组对的数目 II](https://leetcode.cn/problems/find-the-count-of-monotonic-pairs-ii)【dp[i][j],前i个数，以j结尾的方案数】
- [3130. 找出所有稳定的二进制数组 II](https://leetcode.cn/problems/find-all-possible-stable-binary-arrays-ii)【dp[i][j][2] 以0或者1结尾的方案数】
- [887. 鸡蛋掉落](https://leetcode.cn/problems/super-egg-drop)【状态 DP；按操作次数计算可覆盖楼层数，二分转移优化】
- [2713. 矩阵中严格递增的单元格数](https://leetcode.cn/problems/maximum-strictly-increasing-cells-in-a-matrix)【历史记录；按本类状态定义练习】
- [2926. 平衡子序列的最大和](https://leetcode.cn/problems/maximum-balanced-subsequence-sum)【历史记录；按本类状态定义练习】
- [1483. 树节点的第 K 个祖先](https://leetcode.cn/problems/kth-ancestor-of-a-tree-node)【历史记录；按本类状态定义练习】
- [2836. 在传球游戏中最大化函数值](https://leetcode.cn/problems/maximize-value-of-function-in-a-ball-pfassing-game)【历史记录；按本类状态定义练习】
- [2846. 边权重均等查询](https://leetcode.cn/problems/minimum-edge-weight-equilibrium-queries-in-a-tree)【历史记录；按本类状态定义练习】
- [2851. 字符串 K 次转换等于目标串的方案数量](https://leetcode.cn/problems/string-transformation)【历史记录；按本类状态定义练习】
- [3129. 找出所有稳定的二进制数组 I](https://leetcode.cn/problems/find-all-possible-stable-binary-arrays-i)【历史记录；按本类状态定义练习】

## 6. 图论

按算法分类查题，完整选型、C++17 模板与 复习计划见[图论专题复习手册](06-图论.md)。两处分类名称和顺序一致。

### 1. 图的遍历与连通性

模板见[图论手册第 1 节](06-图论.md#1-图的遍历与连通性)。

- [127. 单词接龙](https://leetcode.cn/problems/word-ladder)【双向 BFS；利用通配中间态减少邻接状态生成成本】
- [130. 被围绕的区域](https://leetcode.cn/problems/surrounded-regions)【逆向搜索；从边界 `'O'` 开始标记，剩余内部 `'O'` 填充】
- [133. 克隆图](https://leetcode.cn/problems/clone-graph)【哈希表 + DFS/BFS；保存原节点到新节点的映射防止死循环】
- [200. 岛屿数量](https://leetcode.cn/problems/number-of-islands)【网格 DFS/BFS；原地沉岛并统计连通分量】
- [399. 除法求值](https://leetcode.cn/problems/evaluate-division)【带权图搜索；变量为节点、比值为边权并沿路径相乘】
- [433. 最小基因变化](https://leetcode.cn/problems/minimum-genetic-mutation)【单向/双向 BFS；每次修改一个字符求最少变化次数】
- [909. 蛇梯棋](https://leetcode.cn/problems/snakes-and-ladders)【状态图 BFS；将一维编号映射到棋盘坐标后模拟掷骰】
- [2101. 引爆最多的炸弹](https://leetcode.cn/problems/detonate-the-maximum-bombs)【建有向图 + DFS/BFS；从每个起点统计可达炸弹数量】
- [2258. 逃离火灾](https://leetcode.cn/problems/escape-the-spreading-fire)【多源 BFS + 答案二分；先预处理火势到达时间，再检查逃生可行性】
- [2385. 感染二叉树需要的总时间](https://leetcode.cn/problems/amount-of-time-for-binary-tree-to-be-infected)【树转无向图 + BFS；求感染起点到最远节点的距离】
- [2065. 最大化一张图中的路径价值](https://leetcode.cn/problems/maximum-path-quality-of-a-graph)【限时 DFS；允许经过重复节点但边和时间必须满足约束】
- [2685. 统计完全连通分量的数量](https://leetcode.cn/problems/count-the-number-of-complete-components)【DFS/BFS + 边数统计；比较边数与完全图理论边数】
- [1971. 寻找图中是否存在路径](https://leetcode.cn/problems/find-if-path-exists-in-graph)【DFS/BFS/并查集；连通性判定】

- [841. 钥匙和房间](https://leetcode.cn/problems/keys-and-rooms)【图遍历；检查可访问节点数】

### 2. 并查集

模板见[图论手册第 2 节](06-图论.md#2-并查集)。

- [547. 省份的数量](https://leetcode.cn/problems/number-of-provinces)【并查集或 DFS；统计无向图的连通分量】
- [684. 冗余连接](https://leetcode.cn/problems/redundant-connection)【并查集；首次合并失败的边会在当前图中形成环】
- [721. 账户合并](https://leetcode.cn/problems/accounts-merge)【邮箱映射 + 并查集；将共享邮箱的账户连接起来】
- [924. 尽量减少恶意软件的传播](https://leetcode.cn/problems/minimize-malware-spread)【并查集；统计每个连通块的感染源数量和规模】
- [928. 尽量减少恶意软件的传播 II](https://leetcode.cn/problems/minimize-malware-spread-ii)【枚举删除源 + 连通块统计；比较能阻止的感染规模】
- [1998. 数组的最大公因数排序](https://leetcode.cn/problems/gcd-sort-of-an-array)【质因数分解 + 并查集；按公共质因数连接可交换元素】
- [2709. 最大公约数遍历](https://leetcode.cn/problems/greatest-common-divisor-traversal)【质因数分解 + 连通性；判断所有元素是否属于同一连通块】
- [305. 岛屿数量 II](https://leetcode.cn/problems/number-of-islands-ii)【动态并查集；每次将新陆地与相邻陆地合并】

### 3. 拓扑排序与 DAG

模板见[图论手册第 3 节](06-图论.md#3-拓扑排序与-dag)。

- [310. 最小高度树](https://leetcode.cn/problems/minimum-height-trees)【拓扑剥叶；不断删除叶子，最后剩余节点是树中心】
- [207. 课程表](https://leetcode.cn/problems/course-schedule)【入度统计 + Kahn；判断拓扑序是否覆盖所有课程】
- [210. 课程表 II](https://leetcode.cn/problems/course-schedule-ii)【BFS 拓扑排序；记录入度为 0 的节点弹出顺序】
- [2603. 收集树中金币](https://leetcode.cn/problems/collect-coins-in-a-tree)【分层剥叶；先删除无金币叶子，再处理可往返的边】
- [329. 矩阵中的最长递增路径](https://leetcode.cn/problems/longest-increasing-path-in-a-matrix)【记忆化 DFS / 拓扑分层；严格递增保证无环】
- [797. 所有可能的路径](https://leetcode.cn/problems/all-paths-from-source-to-target)【DAG 全路径枚举；DFS + 回溯】

### 4. 最短路与状态搜索

模板见[图论手册第 4 节](06-图论.md#4-最短路与状态搜索)。

- [407. 接雨水 II](https://leetcode.cn/problems/trapping-rain-water-ii)【边界优先队列；从最低边界向内扩展并维护当前水位】
- [743. 网络延迟时间](https://leetcode.cn/problems/network-delay-time)【Dijkstra；非负边权单源最短路】
- [1334. 阈值距离内邻居最少的城市](https://leetcode.cn/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance)【Floyd；枚举中间点求全源最短路】
- [1976. 到达目的地的方案数](https://leetcode.cn/problems/number-of-ways-to-arrive-at-destination)【Dijkstra + 方案计数；最短距离相同时累加路径数】
- [2045. 到达目的地的第二短时间](https://leetcode.cn/problems/second-minimum-time-to-reach-destination)【最短/次短距离；结合红绿灯等待时间进行状态更新】
- [2642. 设计可以求最短路径的图类](https://leetcode.cn/problems/design-graph-with-shortest-path-calculator)【Dijkstra 封装；动态加边后按查询重新求最短路】
- [2812. 找出最安全路径](https://leetcode.cn/problems/find-the-safest-path-in-a-grid)【多源 BFS 预处理安全距离；二分安全系数或求最大瓶颈路】
- [2959. 关闭分部的可行集合数目](https://leetcode.cn/problems/number-of-possible-sets-of-closing-branche)【子集枚举 + Floyd；检查保留节点之间的距离约束】
- [3112. 访问消失节点的最少时间](https://leetcode.cn/problems/minimum-time-to-visit-disappearing-nodes)【带截止时间的 Dijkstra；只扩展能及时到达的节点】
- [847. 访问所有节点的最短路径](https://leetcode.cn/problems/shortest-path-visiting-all-nodes)【状态压缩 BFS；状态为当前位置与已访问节点集合】
- [1368. 使网格图至少有一条有效路径的最小代价](https://leetcode.cn/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid)【0-1 BFS；免费沿箭头走，改变方向代价为 1】
- [1293. 网格中的最短路径](https://leetcode.cn/problems/shortest-path-in-a-grid-with-obstacles-elimination)【BFS 状态含剩余消除次数；按格子去重不足】
- [1631. 最小体力消耗路径](https://leetcode.cn/problems/path-with-minimum-effort)【最小化路径最大边权；Dijkstra 或二分 + BFS】
- [1786. 从第一个节点出发到最后一个节点的受限路径数](https://leetcode.cn/problems/number-of-restricted-paths-from-first-to-last-node)【先 Dijkstra 求到终点距离，再按距离递减做记忆化 DP】

### 5. 最小生成树

模板见[图论手册第 5 节](06-图论.md#5-最小生成树)。

- [1135. 连接所有城市的最低成本](https://leetcode.cn/problems/connecting-cities-with-minimum-cost)【Kruskal；按边权排序并用并查集合并不同连通块】
- [1168. 水资源分配优化](https://leetcode.cn/problems/optimize-water-distribution-in-a-village)【虚拟源点 + 最小生成树；把每口井的建造成本视为源点边】
- [1584. 连接所有点的最小费用](https://leetcode.cn/problems/min-cost-to-connect-all-points)【Prim；每轮选择距离当前生成树最近的点并松弛】
- [1584. 连接所有点的最小费用](https://leetcode.cn/problems/min-cost-to-connect-all-points)【Kruskal；按曼哈顿距离排序并用并查集选边】
- [1489. 找到最小生成树里的关键边和伪关键边](https://leetcode.cn/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree)【Kruskal 重跑；分别强制加入或禁用边判断关键性】

### 6. 二分图与匹配

模板见[图论手册第 6 节](06-图论.md#6-二分图与匹配)。

- [785. 判断二分图](https://leetcode.cn/problems/is-graph-bipartite)【BFS/DFS 染色；相邻节点必须属于不同颜色】
- [886. 可能的二分法](https://leetcode.cn/problems/possible-bipartition)【二分图染色；将互相排斥关系建成冲突边】
- [3373. 连接两棵树后最大目标节点数目 II](https://leetcode.cn/problems/maximize-the-number-of-target-nodes-after-connecting-trees-ii)【树的奇偶距离对应二分染色；统计两类节点数量】
- [LCP 04. 覆盖](https://leetcode.cn/problems/broken-board-dominoes)【二分图最大匹配；将可放置骨牌的位置看作左右部节点】
- [1820. 最多邀请的个数](https://leetcode.cn/problems/maximum-number-of-accepted-invitations)【二分图最大匹配；逐点寻找增广路】

### 7. 欧拉路径与回路

模板见[图论手册第 7 节](06-图论.md#7-欧拉路径与回路)。

- [332. 重新安排行程](https://leetcode.cn/problems/reconstruct-itinerary)【Hierholzer + 有序边；回溯后序加入答案保证字典序】
- [753. 破解保险箱](https://leetcode.cn/problems/cracking-the-safe)【De Bruijn 图欧拉回路；边表示密码片段转移】
- [2097. 合法重新排列数对](https://leetcode.cn/problems/valid-arrangement-of-pairs)【Hierholzer；按出入度选择起点】

### 8. 桥与割点

模板见[图论手册第 8 节](06-图论.md#8-桥与割点)。

- [1192. 查找集群内的关键连接](https://leetcode.cn/problems/critical-connections-in-a-network)【Tarjan 桥；用 `dfn` 与 `low` 判断删除后会断开的边】

### 9. 函数图与环

模板见[图论手册第 9 节](06-图论.md#9-函数图与环)。

- [684. 冗余连接](https://leetcode.cn/problems/redundant-connection)【无向基环树 + 并查集；寻找形成环的冗余边】
- [685. 冗余连接 II](https://leetcode.cn/problems/redundant-connection-ii)【有向基环树；同时处理入度为 2 和有向环】
- [2127. 参加会议的最多员工数](https://leetcode.cn/problems/maximum-employees-to-be-invited-to-a-meeting)【内向基环树；比较最长环与多个二元环加最长入链】
- [2359. 找到离给定两个节点最近的节点](https://leetcode.cn/problems/find-closest-node-to-given-two-nodes)【分别计算两源距离；选择双方都可达时最大距离最小的节点】
- [2360. 图中的最长环](https://leetcode.cn/problems/longest-cycle-in-a-graph)【拓扑剥离或时间戳 DFS；计算每个有向环的长度】
- [2876. 有向图访问计数](https://leetcode.cn/problems/count-visited-nodes-in-a-directed-graph)【基环树 + 反向拓扑 DP；环上节点继承环长】
- [2608. 图中的最短环](https://leetcode.cn/problems/shortest-cycle-in-a-graph)【逐点 BFS；由非树边构造候选环】

### 10. 树上算法

模板见[图论手册第 10 节](06-图论.md#10-树上算法)。

- [2477. 到达首都的最少油耗](../src/leetcode/搜索/2477_minimum_fuel_cost.cc)【树形 DFS；按子树人数向上汇聚并计算车辆数量】
- [3786. 树组的交互代价总和](https://leetcode.cn/problems/total-sum-of-interaction-cost-in-tree-groups)【树上边贡献法；后序 DFS 统计各组子树数量】
- [6942. 树中可以形成回文的路径数](https://leetcode.cn/problems/count-paths-that-can-form-a-palindrome-in-a-tree)【树上路径状态；用位掩码表示字符奇偶性并统计可配对路径】
- [236. 二叉树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree) 【模式：状态上传；递归寻找左右子树中的目标，根据返回值决策】
- [235. 二叉搜索树的最近公共祖先](../src/leetcode/图论/235_lowest_common_ancestor_of_a_binary_search_tree.cc)【BST 性质；根据节点值关系沿一条路径定位最近公共祖先】
- [1123. 最深叶节点的最近公共祖先](../src/leetcode/图论/1123_lowest_common_ancestor_of_deepest_leaves.cc)【后序遍历与树形 DP；比较左右子树最深叶深度】
- [1483. 树节点的第 K 个祖先](https://leetcode.cn/problems/kth-ancestor-of-a-tree-node)【倍增；预处理 `2^j` 级祖先】
- [834. 树中距离之和](https://leetcode.cn/problems/sum-of-distances-in-tree)【换根 DP；第一次统计子树，第二次向子节点换根】
- [687. 最长同值路径](https://leetcode.cn/problems/longest-univalue-path)【树形 DP；维护向下的同值链】
- [2246. 相邻字符不同的最长路径](https://leetcode.cn/problems/longest-path-with-different-adjacent-characters)【树形 DP；每个节点保留满足条件的两条最长向下链】
- [2673. 使二叉树所有路径值相等的最小代价](https://leetcode.cn/problems/make-costs-of-paths-equal-in-a-binary-tree)【模式：贪心/树形 DP；核心：自底向上平衡左右子树代价】
- [2920. 收集所有金币可获得的最大积分](https://leetcode.cn/problems/maximum-points-after-collecting-coins-from-all-nodes)【树形 DP】
- [2846. 边权重均等查询](https://leetcode.cn/problems/minimum-edge-weight-equilibrium-queries-in-a-tree)【LCA + 路径频次统计】

### 11. 网络流与最小割

模板见[图论手册第 11 节](06-图论.md#11-网络流与最小割)。

- [7rLGCR. 守卫城堡](https://leetcode.cn/problems/7rLGCR)【网络流/最小割；将防守和攻击限制建模为容量】

## 7. 智力与逻辑

完整题面、练习前提、推导与复习计划见[智力与逻辑专题复习手册](07-智力与逻辑.md)。以下为本地面试题；没有 LeetCode 原题的条目不分配题号。水桶可对应 LC 365，双球为 LC 887 的两个球特例。

- [经典题：5L 和 3L 桶量出 4L](07-智力与逻辑.md#1-状态搜索5l-和-3l-量出-4l)【状态搜索与最大公约数；区分单桶目标与两桶合计目标】
- [经典题：1000 瓶找毒药](07-智力与逻辑.md#2-信息编码1000-瓶找毒药)【二进制编码；一轮观察最少 10 只鼠】
- [经典题：25 匹马选最快 3 匹](07-智力与逻辑.md#3-候选剪枝25-匹马选最快-3-匹)【偏序与候选剪枝；标准条件下 7 场，末轮仅剩五个候选】
- [经典题：连续 5 次同面判断硬币](07-智力与逻辑.md#4-贝叶斯推断连续-5-次同面判断硬币)【贝叶斯；先明确先验、公平性以及“同面”的观察事件】
- [经典题：天平找 7 球中的异球](07-智力与逻辑.md#5-信息区分天平找-7-球中的异球)【三叉决策树；已知轻重 2 次，未知方向 3 次，需提供称量构造】
- [经典题：两个小球求临界楼层](07-智力与逻辑.md#6-最坏情况决策两个小球求临界楼层)【最坏情况 DP 与递减步长；100 层最坏 14 次】
- [经典题：20 球拿 1、2、4，末拿输](07-智力与逻辑.md#7-终局反转20-球拿-124末拿输)【终局反转；先手留 3k+1，取完是立即输】

- [经典题：两根绳子计时 45 分钟](07-智力与逻辑.md#8-事件同步两根绳子计时-45-分钟)【事件同步与剩余燃烧时间；先得到 30 分钟，再得到 15 分钟，不能按绳长计时】
- [经典题：四人过桥与手电筒](07-智力与逻辑.md#9-调度与状态搜索四人过桥与手电筒)【1、2、5、10 分钟最短总计 17；手电往返成本与带权状态搜索】
- [经典题：100 个囚犯与灯泡](07-智力与逻辑.md#10-信息汇总100-个囚犯与灯泡)【初始灯灭、公平进入；普通囚犯各开灯一次，计数者关灯累计 99 次】

## 8. 并发与同步

状态建模、C++17 核心模板、无直接原题的完整题面与代码，以及 复习计划见[并发与同步专题复习手册](08-并发与同步.md)。

### 1. 顺序与轮次协调

- [1114. 按序打印](https://leetcode.cn/problems/print-in-order)【阶段状态；保证 first、second、third 的回调顺序】
- [1115. 交替打印 FooBar](https://leetcode.cn/problems/print-foobar-alternately)【轮次状态；两个线程交替输出】
- [1116. 打印零与奇偶数](https://leetcode.cn/problems/print-zero-even-odd)【三个角色交接执行权；终止时唤醒等待者】
- [1195. 多线程 Fizz Buzz](https://leetcode.cn/problems/fizz-buzz-multithreaded)【四种互斥谓词分派；共享计数顺序递增】

### 2. 分组同步与资源互斥

- [1117. H2O 生成](https://leetcode.cn/problems/building-h2o)【每组两个 H 和一个 O；组间输出不得交叉】
- [1226. 哲学家进餐](https://leetcode.cn/problems/the-dining-philosophers)【多锁顺序与死锁避免；区分无死锁与无饥饿】
- [1279. 红绿灯路口](https://leetcode.cn/problems/traffic-light-controlled-intersection)【切灯与过车互斥；同一路绿灯不重复切换】

### 3. 阻塞队列与动态任务调度

- [1188. 设计有限阻塞队列](https://leetcode.cn/problems/design-bounded-blocking-queue)【满时等空间、空时等元素；双条件变量】
- [1242. 多线程网络爬虫](https://leetcode.cn/problems/web-crawler-multithreaded)【同主机过滤、原子去重；队列与活跃计数联合判定结束】

### 4. 本地面试扩展

以下条目没有完全对应的 LeetCode 原题，题面与代码集中在模板中。

- [本地题：支持关闭并排空的 MPMC 队列](08-并发与同步.md#4-有界阻塞队列)【关闭时广播；拒绝新写入，消费已有数据后退出】
- [本地题：固定 worker 并行处理有限批次](08-并发与同步.md#5-动态任务调度与爬虫)【有界并发、唯一领取、异常记录和 join；追问整体超时】
- [本地题：多线程计数器](08-并发与同步.md#61-多线程计数器)【原子递增；relaxed 仅负责计数，join 后读取最终结果】
- [本地题：两个栈实现线程安全队列](08-并发与同步.md#62-两个栈实现线程安全队列)【整次转移与弹出同锁保护；tryPop 不等待元素到来】
- [本地题：读写锁保护的共享数据](08-并发与同步.md#63-读写锁保护的共享数据)【读共享、写独占；不承诺公平性与锁升级】

## 9. 业务实现与工程工具

六类本地业务题的题面、递进代码与边界场景统一见 [通用系统设计](../system-design/02-通用系统设计.md#8-业务状态与可靠执行)。

- [本地题：幂等接口](../system-design/02-通用系统设计.md#81-幂等接口)【请求身份、同键异参、固定结果与业务事务】
- [本地题：资源预占](../system-design/02-通用系统设计.md#82-资源预占)【容量守恒、重复预占、确认与释放互斥】
- [本地题：租约领取](../system-design/02-通用系统设计.md#83-租约领取)【领取 token、到期重领、续租与旧 worker 写回】
- [本地题：Outbox 可靠事件](../system-design/02-通用系统设计.md#84-outbox-可靠事件)【业务与事件同事务、重复投递、消费去重】
- [本地题：版本投影](../system-design/02-通用系统设计.md#85-版本投影)【版本比较、乱序去重、删除墓碑】
- [本地题：金额分摊](../system-design/02-通用系统设计.md#86-金额分摊)【整数金额、尾差、最大余数法与总额守恒】

## 附录：工程小技巧

### 1. 数组快速清零
在 C++ 中，局部变量（栈上分配）默认包含随机垃圾值。使用以下语法可实现极致高效的清零：
```cpp
int arr[9][9] = {0}; // 显式初始化第一个元素为 0，其余元素自动补零
int arr[9][9] = {};  // C++11 简写，全员清零
```
- **注意**：如果不加 `{0}`，数组内容将不可预测，这是初学者最常见的 Bug 来源。
- **性能**：编译器通常会将其优化为内联的 `memset` 或专门的 CPU 指令，比手动 `for` 循环快得多。

### 2. 字符串单词拆分 (stringstream)
在处理以空格分隔的字符串（如“hello world”）时，手动控制指针解析既繁琐又容易出错（需考虑首尾空格、多空格等情况）。
```cpp
#include <sstream>
string s = "  hello   world  ";
stringstream ss(s);
string word;
while (ss >> word) {
    // 自动跳过所有空格，依次提取出 "hello" 和 "world"
}
```
- **优势**：逻辑极简，代码鲁棒性极强，是面试中处理字符串解析的首选方案。

### 3. 字符分类与大小写转换

| 函数名 | 检查内容 | 对应描述 |
| --- | --- | --- |
| `isdigit(c)` | 是否为数字（0–9） | 数字字符 |
| `isalpha(c)` | 是否为字母（a-z、A-Z） | 纯字符/字母 |
| `isalnum(c)` | 是否为字母或数字 | 字母数字混合 |
| `tolower(c)` | 转换为小写 | 小写转换 |
| `toupper(c)` | 转换为大写 | 大写转换 |

## 参考
- [leetcode](https://leetcode.cn/)
- [灵茶山艾府](https://leetcode.cn/u/endlesscheng/)
- [宫水三叶](https://github.com/SharingSource/LogicStack-LeetCode)
- [代码随想录](https://github.com/youngyangyang04/leetcode-master)
- https://oi-wiki.org/
- https://zerotrac.github.io/leetcode_problem_rating/
- https://cp-algorithms.com/
- https://leetcode.cn/circle/discuss/tXLS3i/
- https://leetcode.Studyplan/selected-coding-interview/
