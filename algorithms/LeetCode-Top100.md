# 面试高频 Top 100

## 1. 基础算法

- [1. 两数之和](https://leetcode.cn/problems/two-sum)【在线 Hash Map；一边查补数，一边存当前数】
- [3. 无重复字符的最长子串](https://leetcode.cn/problems/longest-substring-without-repeating-characters)【不定长窗口；用索引 Map 或计数数组维护无重复约束】
- [8. 字符串转换整数（atoi）](https://leetcode.cn/problems/string-to-integer-atoi)【字符串解析；处理前导空格、符号、非法字符与整数溢出】
- [11. 盛最多水的容器](https://leetcode.cn/problems/container-with-most-water)【移动短板；短板不动无法得到更优解】
- [15. 三数之和](https://leetcode.cn/problems/3sum)【排序 + 双指针；枚举第一个数后，对撞寻找其余两数并去重】
- [26. 删除有序数组中的重复项](https://leetcode.cn/problems/remove-duplicates-from-sorted-array)【同向快慢指针；读指针扫描，写指针维护去重结果的尾部】
- [31. 下一个排列](https://leetcode.cn/problems/next-permutation)【找 pivot，再交换并反转后缀】
- [42. 接雨水](https://leetcode.cn/problems/trapping-rain-water)【处理较低边界；其蓄水上界已被确定】
- [45. 跳跃游戏 II](https://leetcode.cn/problems/jump-game-ii)【维护当前层可达边界与下一层最远位置，维护当前 `cur_max_dis`、全局 `max_dis`】
- [49. 字母异位词分组](https://leetcode.cn/problems/group-anagrams)【等类规约；排序字符串或字符频次作为 Map 的 Key】
- [55. 跳跃游戏](https://leetcode.cn/problems/jump-game)【维护最远可达位置】
- [56. 合并区间](https://leetcode.cn/problems/merge-intervals)【按起点排序后只维护当前合并区间】
- [75. 颜色分类](https://leetcode.cn/problems/sort-colors)【荷兰国旗；`left`、`cur`、`right` 分别维护 0 区、未知区和 2 区】
- [76. 最小覆盖子串](https://leetcode.cn/problems/minimum-window-substring)【需求计数 + 窗口计数；覆盖目标后极致收缩左边界】
- [125. 验证回文串](https://leetcode.cn/problems/valid-palindrome)【首尾夹逼；跳过非字母数字字符后比较】
- [128. 最长连续序列](https://leetcode.cn/problems/longest-consecutive-sequence)【Hash Set + 智能起点；仅从 `x - 1` 不存在的位置开始扩展】
- [141. 环形链表](https://leetcode.cn/problems/linked-list-cycle)【Floyd 判环；快指针每次两步、慢指针每次一步，相遇即存在循环】
- [142. 环形链表 II](https://leetcode.cn/problems/linked-list-cycle-ii)【Floyd 找环入口；相遇后将一指针移回起点，两指针同步前进再次相遇于入口】
- [148. 链表归并排序](https://leetcode.cn/problems/sort-list)【归并排序；快慢指针拆分链表，再合并两个有序链表】
- [167. 两数之和 II - 输入有序数组](https://leetcode.cn/problems/two-sum-ii-input-array-is-sorted)【双指针夹逼；利用有序性按和的大小收缩搜索空间】
- [189. 轮转数组](https://leetcode.cn/problems/rotate-array)【三次翻转实现原地位移】
- [209. 长度最小的子数组](https://leetcode.cn/problems/minimum-size-subarray-sum)【正数数组窗口和；和满足目标后收缩】
- [215. 数组中的第 K 个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array)【快速选择/最小堆；平均 `O(n)` 定位第 K 大元素】
- [239. 滑动窗口最大值](https://leetcode.cn/problems/sliding-window-maximum)【固定窗口 + 单调队列；队首始终是窗口最大值候选】
- [283. 移动零](https://leetcode.cn/problems/move-zeroes)【同向快慢指针；读指针扫描非零元素，写指针维护写入位置】
- [287. 寻找重复数](https://leetcode.cn/problems/find-the-duplicate-number)【数组映射成链表 + Floyd 找环；不修改原数组，在 `O(n)` 时间和 `O(1)` 空间内找到重复数】
- [295. 数据流的中位数](https://leetcode.cn/problems/find-median-from-data-stream)【对顶堆；最大堆维护较小一半、最小堆维护较大一半，堆顶给出中位数】
- [347. 前 K 个高频元素](https://leetcode.cn/problems/top-k-frequent-elements)【频次统计 + 堆或桶排序；提取高频元素】
- [438. 找到字符串中所有字母异位词](https://leetcode.cn/problems/find-all-anagrams-in-a-string)【固定窗口 + 字符频次；窗口长度等于模式串长度】

## 2. 数据结构

- [2. 两数相加](https://leetcode.cn/problems/add-two-numbers)【模式：模拟加法；注意进位处理与 Dummy Node 的使用】
- [19. 删除链表的倒数第 N 个结点](https://leetcode.cn/problems/remove-nth-node-from-end-of-list)【模式：快慢指针；利用 `n` 步位移差定位倒数第 `n+1` 个节点】
- [20. 有效的括号](https://leetcode.cn/problems/valid-parentheses)【栈匹配】
- [21. 合并两个有序链表](https://leetcode.cn/problems/merge-two-sorted-lists)【模式：双指针归并；合并有序链表的基础】
- [23. 合并 K 个升序链表](https://leetcode.cn/problems/merge-k-sorted-lists)【分治归并/最小堆；每次合并两个有序链表或弹出当前最小节点】
- [24. 两两交换链表中的节点](../src/leetcode/基础算法/模拟/24_swap_nodes_in_pairs.cc)【链表分段操作；用哨兵节点和指针调整完成相邻节点交换】
- [25. K 个一组翻转链表](https://leetcode.cn/problems/reverse-nodes-in-k-group)【模式：分段翻转；先求长度确定组数，利用头插法完成翻转】
- [48. 旋转图像](https://leetcode.cn/problems/rotate-image)【转置 + 水平翻转】
- [84. 柱状图中最大的矩形](https://leetcode.cn/problems/largest-rectangle-in-histogram)【模式：左右扩展边界；利用单调栈确定每个柱子的左右边界】
- [88. 合并两个有序数组](https://leetcode.cn/problems/merge-sorted-array)【从后向前双指针写入】
- [94. 二叉树的中序遍历](https://leetcode.cn/problems/binary-tree-inorder-traversal)【模式：栈迭代；左孩子一路入栈，弹栈后访问右子树】
- [98. 验证二叉搜索树](https://leetcode.cn/problems/validate-binary-search-tree)【中序遍历或上下界递归；保证子树所有节点满足全局范围】
- [101. 对称二叉树](https://leetcode.cn/problems/symmetric-tree)【镜像分治；判断 `L->left` 与 `R->right`、`L->right` 与 `R->left`】
- [102. 二叉树的层序遍历](https://leetcode.cn/problems/binary-tree-level-order-traversal)【BFS；利用队列按层处理，`size` 控制当前层边界】
- [104. 二叉树的最大深度](https://leetcode.cn/problems/maximum-depth-of-binary-tree)【DFS；`max(left, right) + 1`】
- [105. 从前序与中序遍历序列构造二叉树](https://leetcode.cn/problems/construct-binary-tree-from-preorder-and-inorder-traversal)【结构重建；利用前序定根，中序划分左右子树区间】
- [146. LRU 缓存](https://leetcode.cn/problems/lru-cache)【哈希表 + 双向链表；实现 `O(1)` 的访问与淘汰】
- [155. 最小栈](https://leetcode.cn/problems/min-stack)【双栈/辅助栈；同步维护当前最小值】
- [160. 相交链表](https://leetcode.cn/problems/intersection-of-two-linked-lists)【双指针同步；`a+c+b = b+c+a`，消除长度差实现首遇】
- [169. 多数元素](https://leetcode.cn/problems/majority-element)【摩尔投票法；抵消不同元素后保留多数候选】
- [199. 二叉树的右视图](https://leetcode.cn/problems/binary-tree-right-side-view)【BFS 记录层末节点，或 DFS 优先访问右子树】
- [206. 反转链表](https://leetcode.cn/problems/reverse-linked-list)【迭代反转；利用 `pre`、`cur`、`next` 三指针完成原地调向】
- [208. 实现 Trie（前缀树）](https://leetcode.cn/problems/implement-trie-prefix-tree)【前缀树；支持字符串插入、完整单词查询和前缀查询】
- [224. 基本计算器](https://leetcode.cn/problems/basic-calculator)【符号栈模拟；利用栈维护括号层级的正负号】
- [226. 翻转二叉树](https://leetcode.cn/problems/invert-binary-tree)【递归或层序；交换左右子节点】
- [230. 二叉搜索树中第 K 小的元素](https://leetcode.cn/problems/kth-smallest-element-in-a-bst)【中序遍历；利用 BST 中序递增特性提前停止】
- [234. 回文链表](../src/leetcode/数据结构/234_palindrome_linked_list.cc)【快慢指针 + 反转链表；`O(1)` 额外空间判断回文】
- [236. 二叉树的最近公共祖先](https://leetcode.cn/problems/lowest-common-ancestor-of-a-binary-tree)【状态上传；递归寻找左右子树中的目标并据返回值决策】
- [297. 二叉树的序列化与反序列化](../src/leetcode/图论/297_serialize_and_deserialize_binary_tree.cc)【树遍历与编码设计；保证空节点信息可恢复结构】
- [394. 字符串解码](https://leetcode.cn/problems/decode-string)【栈模拟嵌套结构】
- [739. 每日温度](https://leetcode.cn/problems/daily-temperatures)【单调栈；栈中存储索引，用于计算下标差值】

## 3. 数学

- [9. 回文数](https://leetcode.cn/problems/palindrome-number)【反转后一半数字，避免整数溢出】
- [136. 只出现一次的数字](https://leetcode.cn/problems/single-number)【异或抵消】

## 4. 搜索

- [4. 寻找两个正序数组的中位数](https://leetcode.cn/problems/median-of-two-sorted-arrays)【二分划分；在较短数组上寻找切割点，平衡左右两侧元素数量】
- [17. 电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number)【多叉树回溯；每一位从电话按键映射中选择一个字符】
- [22. 括号生成](https://leetcode.cn/problems/generate-parentheses)【回溯 + 括号余额】
- [33. 搜索旋转排序数组](https://leetcode.cn/problems/search-in-rotated-sorted-array)【旋转数组二分；判断一侧有序区间后收缩范围】
- [34. 在排序数组中查找元素的第一个和最后一个位置](https://leetcode.cn/problems/find-first-and-last-position-of-element-in-sorted-array)【两次边界二分；分别查找第一个和最后一个目标位置】
- [39. 组合总和](https://leetcode.cn/problems/combination-sum)【可重复组合；递归继续从当前下标选择】
- [46. 全排列](https://leetcode.cn/problems/permutations)【排列回溯；用 `used` 标记当前路径已经使用的元素】
- [69. x 的平方根](../src/leetcode/数学/69_sqrt_x.cc)【二分查找；在有序答案空间中寻找平方不超过 `x` 的最大整数】
- [74. 搜索二维矩阵](https://leetcode.cn/problems/search-a-2d-matrix)【二分查找；将矩阵视为一维有序数组】
- [153. 寻找旋转排序数组中的最小值](https://leetcode.cn/problems/find-minimum-in-rotated-sorted-array)【比较 `mid` 与右端点；定位旋转点所在的无序区间】
- [162. 寻找峰值](https://leetcode.cn/problems/find-peak-element)【局部单调二分】

## 5. 动态规划

- [5. 最长回文子串](https://leetcode.cn/problems/longest-palindromic-substring)【中心扩展或区间 DP】
- [53. 最大子数组和](https://leetcode.cn/problems/maximum-subarray)【Kadane 算法】
- [70. 爬楼梯](https://leetcode.cn/problems/climbing-stairs)【线性递推；当前状态由前两级转移】
- [72. 编辑距离](https://leetcode.cn/problems/edit-distance)【双序列 DP；插入、删除、替换对应三种转移】
- [1143. 最长公共子序列](https://leetcode.cn/problems/longest-common-subsequence)【双序列动态规划；比较末尾字符并转移到更短前缀】
- [121. 买卖股票的最佳时机](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock)【一次交易；维护历史最低买入价与最大收益】
- [122. 买卖股票的最佳时机 II](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-ii)【无限次交易；累加所有正向价格差】
- [123. 买卖股票的最佳时机 III](https://leetcode.cn/problems/best-time-to-buy-and-sell-stock-iii)【最多两次交易；状态机或四状态 DP】
- [139. 单词拆分](https://leetcode.cn/problems/word-break)【DP + 哈希集合；`dp[i]` 表示前缀是否可拆分】
- [152. 乘积最大子数组](https://leetcode.cn/problems/maximum-product-subarray)【维护最大值和最小值；负数会交换两者】
- [198. 打家劫舍](https://leetcode.cn/problems/house-robber)【状态机；当前房屋在偷与不偷之间选择】
- [300. 最长递增子序列](https://leetcode.cn/problems/longest-increasing-subsequence)【维护各长度的最小结尾；更小结尾总是不劣】
- [322. 零钱兑换](https://leetcode.cn/problems/coin-change)【完全背包最值；求凑成金额的最少硬币数】
- [337. 打家劫舍 III](https://leetcode.cn/problems/house-robber-iii)【树上选/不选状态；父子节点不能同时选择】
- [416. 分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum)【0/1 背包可达性；目标容量为总和的一半】

## 6. 图论

- [133. 克隆图](https://leetcode.cn/problems/clone-graph)【哈希表 + DFS/BFS；保存原节点到新节点的映射防止死循环】
- [207. 课程表](https://leetcode.cn/problems/course-schedule)【入度统计 + Kahn；判断拓扑序是否覆盖所有课程】
- [210. 课程表 II](https://leetcode.cn/problems/course-schedule-ii)【BFS 拓扑排序；记录入度为 0 的节点弹出顺序】
- [994. 腐烂的橘子](https://leetcode.cn/problems/rotting-oranges)【多源 BFS；所有腐烂橘子同时作为初始层扩散】

## 专题：区间查询与统计

- [253. 会议室 II](https://leetcode.cn/problems/meeting-rooms-ii)【扫描线/最小堆；维护同时占用的会议室数量】
- [560. 和为 K 的子数组](https://leetcode.cn/problems/subarray-sum-equals-k)【前缀和 + 频次 Map；查找之前出现过的 `prefix - k`】

## 专题：路径问题

- [62. 不同路径](https://leetcode.cn/problems/unique-paths)【路径计数 DP；`dp[i][j] = dp[i-1][j] + dp[i][j-1]`】
- [79. 单词搜索](https://leetcode.cn/problems/word-search)【网格回溯；临时标记访问，再恢复网格状态】
- [112. 路径总和](https://leetcode.cn/problems/path-sum)【DFS；维护当前路径和，到达叶子节点时校验】
- [124. 二叉树中的最大路径和](https://leetcode.cn/problems/binary-tree-maximum-path-sum)【树形 DP；向父节点只贡献单侧最大收益】
- [127. 单词接龙](https://leetcode.cn/problems/word-ladder)【双向 BFS；利用通配中间态减少邻接状态生成成本】
- [200. 岛屿数量](https://leetcode.cn/problems/number-of-islands)【网格连通分量；DFS/BFS 沉岛标记】
