"""Compile the actual DP handbook snippets and compare them with small oracles."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
HANDBOOK = ROOT / "algorithm-interview/templates/5-动态规划.md"

HARNESS = r"""
long long bruteIndependent(const vector<int>& values, const vector<int>& parent) {
    long long best = 0;
    for (int mask = 0; mask < (1 << values.size()); ++mask) {
        bool valid = true;
        long long sum = 0;
        for (int u = 0; u < (int)values.size(); ++u) if (mask >> u & 1) {
            sum += values[u];
            if (parent[u] >= 0 && (mask >> parent[u] & 1)) valid = false;
        }
        if (valid) best = max(best, sum);
    }
    return best;
}

long long bruteStock(const vector<int>& prices, int day, int sold, bool holding, int k) {
    if (day == (int)prices.size()) return holding ? -INF : 0;
    long long best = bruteStock(prices, day + 1, sold, holding, k);
    if (holding && sold < k)
        best = max(best, prices[day] + bruteStock(prices, day + 1, sold + 1, false, k));
    if (!holding && sold < k)
        best = max(best, -prices[day] + bruteStock(prices, day + 1, sold, true, k));
    return best;
}

long long bruteGame(const vector<int>& a, int l, int r) {
    if (l > r) return 0;
    return max(a[l] - bruteGame(a, l + 1, r), a[r] - bruteGame(a, l, r - 1));
}

int main() {
    assert(maxSubArray({}) == 0 && maxSubArray({-3,-1,-2}) == -1);
    assert(partitionMaxSum({}, 1) == 0);
    assert(rob({}) == 0 && stockProfit({}, 0) == 0);
    assert(minGridPath({}) == 0 && minGridPath({{}}) == 0);
    vector<int> evenCoins = {2};
    assert(coinChange(evenCoins, 3) == -1);
    vector<int> empty;
    assert(coinChange(empty, 0) == 0);
    assert(zeroOneKnapsack({0,0}, {2,3}, 0) == 5);
    assert(twoDimensionalKnapsack({{0,0,2},{0,0,3}},0,0) == 5);
    assert(groupedMinCost({{{1,2},{2,7}}}, 2) == 7);
    assert(groupedMinCost({{{2,1}}}, 1) == -1);
    assert(longestCommonSubsequence("", "abc") == 0);
    assert(minDistance("", "abc") == 3);
    assert(wildcardMatch("", "**") && !wildcardMatch("", "?"));
    assert(longestPalindromeSubsequence("") == 0);
    assert(matrixChainCost({10,20,30}) == 6000);
    assert(countHamiltonianOrders({}, 97) == 1);
    assert(countNoAdjacentEqual(-1) == 0 && countNoAdjacentEqual(0) == 0);
    assert(gameDifference({}) == 0);
    assert(eggDropMoves(1, 0) == 0 && eggDropMoves(1, 8) == 8);
    assert(matrixPower({{1,1},{1,0}},0,100)[0][0] == 1);
    assert(matrixPower({{0}},0,1)[0][0] == 0);

    mt19937 random(20261223);
    for (int trial = 0; trial < 160; ++trial) {
        int n = random() % 8, cap = random() % 10;
        vector<int> a(n), weight(n), value(n), count(n), parent(n,-1);
        vector<vector<int>> children(n);
        for (int i = 0; i < n; ++i) {
            a[i] = (int)(random()%11)-5;
            weight[i] = random()%4; value[i] = (int)(random()%9)-2;
            count[i] = random()%4;
            if (i) { parent[i] = random()%i; children[parent[i]].push_back(i); }
        }
        long long maximum = n ? -INF : 0;
        for (int l=0;l<n;++l) for (int r=l;r<n;++r)
            maximum = max(maximum, accumulate(a.begin()+l,a.begin()+r+1,0LL));
        assert(maxSubArray(a) == maximum);
        vector<int> chainParent(n,-1);
        for (int i=1;i<n;++i) chainParent[i]=i-1;
        assert(rob(a) == bruteIndependent(a,chainParent));
        if(n) assert(treeIndependentSet(children,a,0) == bruteIndependent(a,parent));
        assert(gameDifference(a) == bruteGame(a,0,n-1));
        int lis=0;
        long long knapsack=0, dependency=0;
        for(int mask=0;mask<(1<<n);++mask) {
            int length=0, previous=INT_MIN, cost=0;
            long long gain=0; bool increasing=true, valid=true;
            for(int i=0;i<n;++i) if(mask>>i&1) {
                if(a[i]<=previous) increasing=false;
                previous=a[i]; ++length; cost+=weight[i]; gain+=value[i];
                if(parent[i]>=0 && !(mask>>parent[i]&1)) valid=false;
            }
            if(increasing) lis=max(lis,length);
            if(cost<=cap) { knapsack=max(knapsack,gain); if(valid) dependency=max(dependency,gain); }
        }
        assert(lisLength(a)==lis && lisQuadratic(a)==lis);

        long long lisWays=0;
        for(int mask=1;mask<(1<<n);++mask) {
            int length=0,previous=INT_MIN; bool valid=true;
            for(int i=0;i<n;++i) if(mask>>i&1) {
                if(a[i]<=previous) valid=false;
                previous=a[i]; ++length;
            }
            if(valid && length==lis) ++lisWays;
        }
        assert(lisCount(a)==make_pair(lis,lisWays));
        if(n) {
            vector<vector<int>> tree(n);
            for(int u=1;u<n;++u) { tree[u].push_back(parent[u]); tree[parent[u]].push_back(u); }
            long long best=-INF;
            for(int start=0;start<n;++start) {
                auto walk = [&](auto&& self,int u,int from,long long score)->void {
                    score+=a[u]; best=max(best,score);
                    for(int v:tree[u]) if(v!=from) self(self,v,u,score);
                };
                walk(walk,start,-1,0);
            }
            assert(maximumTreePath(children,a,0)==best);
        }

        assert(zeroOneKnapsack(weight,value,cap)==knapsack);
        if(n) assert(dependentKnapsack(children,weight,value,0,cap)==dependency);
        auto bounded = [&](auto&& self,int i,int remaining)->long long {
            if(i==n) return 0;
            long long best=0;
            for(int take=0;take<=count[i] && take*weight[i]<=remaining;++take)
                best=max(best,1LL*take*value[i]+self(self,i+1,remaining-take*weight[i]));
            return best;
        };
        assert(boundedKnapsack(weight,value,count,cap)==bounded(bounded,0,cap));
        for(int& w:weight) ++w;
        auto unbounded = [&](auto&& self,int i,int remaining)->long long {
            if(i==n) return 0;
            long long best=0;
            for(int take=0;take*weight[i]<=remaining;++take)
                best=max(best,1LL*take*value[i]+self(self,i+1,remaining-take*weight[i]));
            return best;
        };
        assert(completeKnapsack(weight,value,cap)==unbounded(unbounded,0,cap));
        vector<int> prices(n);
        for(int& price:prices) price=random()%8;
        int k=random()%4;
        assert(stockProfit(prices,k)==bruteStock(prices,0,0,false,k));

        auto cooldown = [&](auto&& self,int day,bool hold,bool blocked)->long long {
            if(day==n) return hold ? -INF : 0;
            long long best=self(self,day+1,hold,false);
            if(hold) best=max(best,prices[day]+self(self,day+1,false,true));
            else if(!blocked) best=max(best,-prices[day]+self(self,day+1,true,false));
            return best;
        };
        assert(stockCooldown(prices)==cooldown(cooldown,0,false,false));
        vector<int> limits(n);
        for(int& limit:limits) limit=random()%3;
        auto mixed = [&](auto&& self,int i,int remaining)->long long {
            if(i==n) return 0;
            int copies=limits[i] ? limits[i] : remaining/weight[i];
            long long best=0;
            for(int take=0;take<=copies && take*weight[i]<=remaining;++take)
                best=max(best,1LL*take*value[i]+self(self,i+1,remaining-take*weight[i]));
            return best;
        };
        assert(mixedKnapsack(weight,value,limits,cap)==mixed(mixed,0,cap));



        int bound=1+random()%4;
        auto partition = [&](auto&& self,int start)->long long {
            if(start==n) return 0;
            int maximum=INT_MIN; long long best=-INF;
            for(int len=1;len<=bound && start+len<=n;++len) {
                maximum=max(maximum,a[start+len-1]);
                best=max(best,1LL*maximum*len+self(self,start+len));
            }
            return best;
        };
        assert(partitionMaxSum(a,bound)==partition(partition,0));
        vector<vector<int>> grid(1+random()%4,vector<int>(1+random()%4));
        for(auto& row:grid) for(int& x:row) x=(int)(random()%9)-4;
        auto paths = [&](auto&& self,int row,int column)->long long {
            if(row==(int)grid.size()-1 && column==(int)grid[0].size()-1) return grid[row][column];
            long long best=INF;
            if(row+1<(int)grid.size()) best=min(best,self(self,row+1,column));
            if(column+1<(int)grid[0].size()) best=min(best,self(self,row,column+1));
            return best+grid[row][column];
        };
        assert(minGridPath(grid)==paths(paths,0,0));

        for(auto& row:grid) for(int& x:row) x=random()%2;
        auto pathCount = [&](auto&& self,int row,int column)->int {
            if(grid[row][column]) return 0;
            if(row==(int)grid.size()-1 && column==(int)grid[0].size()-1) return 1;
            int ways=0;
            if(row+1<(int)grid.size()) ways+=self(self,row+1,column);
            if(column+1<(int)grid[0].size()) ways+=self(self,row,column+1);
            return ways;
        };
        assert(gridPathCount(grid,97)==pathCount(pathCount,0,0)%97);
        int square=0;
        for(int row=0;row<(int)grid.size();++row)
            for(int column=0;column<(int)grid[0].size();++column)
                for(int side=1;row+side<=(int)grid.size() && column+side<=(int)grid[0].size();++side) {
                    bool valid=true;
                    for(int i=row;i<row+side;++i) for(int j=column;j<column+side;++j)
                        if(!grid[i][j]) valid=false;
                    if(valid) square=max(square,side*side);
                }
        assert(maximalSquareArea(grid)==square);

        vector<array<int,3>> items;
        vector<vector<pair<int,int>>> groups;
        for(int i=0;i<n;++i) {
            items.push_back({weight[i],count[i],value[i]});
            groups.push_back({{weight[i],value[i]},{count[i],2}});
        }
        long long twoBest=0;
        for(int mask=0;mask<(1<<n);++mask) {
            int first=0,second=0; long long score=0;
            for(int i=0;i<n;++i) if(mask>>i&1) {
                first+=weight[i]; second+=count[i]; score+=value[i];
            }
            if(first<=cap && second<=cap) twoBest=max(twoBest,score);
        }
        assert(twoDimensionalKnapsack(items,cap,cap)==twoBest);
        auto grouped = [&](auto&& self,int i,int remaining)->long long {
            if(i==n) return remaining==0 ? 0 : INF;
            long long best=self(self,i+1,remaining);
            for(auto [w,c]:groups[i]) if(w<=remaining) {
                long long suffix=self(self,i+1,remaining-w);
                if(suffix!=INF) best=min(best,c+suffix);
            }
            return best;
        };
        long long groupBest=grouped(grouped,0,cap);
        assert(groupedMinCost(groups,cap)==(groupBest==INF ? -1 : groupBest));
        vector<int> coins={2,3};
        vector<int> minCoins(cap+1,cap+1); minCoins[0]=0;
        for(int sum=1;sum<=cap;++sum) for(int coin:coins)
            if(sum>=coin) minCoins[sum]=min(minCoins[sum],minCoins[sum-coin]+1);
        assert(coinChange(coins,cap)==(minCoins[cap]>cap ? -1 : minCoins[cap]));

        string text,pattern;
        for(int i=0;i<n;++i) { text+='a'+random()%2; pattern+="ab?*"[random()%4]; }
        auto wild = [&](auto&& self,int i,int j)->bool {
            if(j==n) return i==n;
            if(pattern[j]=='*') return self(self,i,j+1) || (i<n && self(self,i+1,j));
            return i<n && (pattern[j]=='?' || pattern[j]==text[i]) && self(self,i+1,j+1);
        };
        assert(wildcardMatch(text,pattern)==wild(wild,0,0));

        string other=pattern;
        auto edit = [&](auto&& self,int i,int j)->int {
            if(i==n) return n-j;
            if(j==n) return n-i;
            if(text[i]==other[j]) return self(self,i+1,j+1);
            return 1+min({self(self,i+1,j),self(self,i,j+1),self(self,i+1,j+1)});
        };
        if(n<=5) assert(minDistance(text,other)==edit(edit,0,0));
        int common=0;
        for(int mask=0;mask<(1<<n);++mask) {
            string sub;
            for(int i=0;i<n;++i) if(mask>>i&1) sub+=text[i];
            int matched=0;
            for(char c:other) if(matched<(int)sub.size() && sub[matched]==c) ++matched;
            if(matched==(int)sub.size()) common=max(common,matched);
        }
        assert(longestCommonSubsequence(text,other)==common);

        int continuous=0; long long distinct=0;
        for(int i=0;i<n;++i) for(int j=0;j<n;++j) {
            int length=0;
            while(i+length<n && j+length<n && text[i+length]==other[j+length]) ++length;
            continuous=max(continuous,length);
        }
        assert(commonSubstring(text,other)==continuous);
        string target=other.substr(0,n/2);
        for(int mask=0;mask<(1<<n);++mask) {
            string sub;
            for(int i=0;i<n;++i) if(mask>>i&1) sub+=text[i];
            distinct+=sub==target;
        }
        assert(distinctSubsequences(text,target)==distinct);
        string regex;
        for(int i=0;i<n;++i) {
            regex+="ab."[random()%3];
            if(random()%2) regex+='*';
        }
        auto regular = [&](auto&& self,int i,int j)->bool {
            if(j==(int)regex.size()) return i==n;
            bool matches=i<n && (regex[j]=='.' || regex[j]==text[i]);
            if(j+1<(int)regex.size() && regex[j+1]=='*')
                return self(self,i,j+2) || (matches && self(self,i+1,j));
            return matches && self(self,i+1,j+1);
        };
        assert(regexMatch(text,regex)==regular(regular,0,0));

        vector<int> dims(2+random()%5);
        for(int& d:dims) d=1+random()%8;
        auto chain = [&](auto&& self,int left,int right)->long long {
            if(left==right) return 0;
            long long best=INF;
            for(int split=left;split<right;++split)
                best=min(best,self(self,left,split)+self(self,split+1,right)+
                         1LL*dims[left]*dims[split+1]*dims[right+1]);
            return best;
        };
        assert(matrixChainCost(dims)==chain(chain,0,(int)dims.size()-2));

        int palindrome=0;
        for(int mask=0;mask<(1<<n);++mask) {
            string sub;
            for(int i=0;i<n;++i) if(mask>>i&1) sub+=text[i];
            string reversed=sub; reverse(reversed.begin(),reversed.end());
            if(sub==reversed) palindrome=max(palindrome,(int)sub.size());
        }
        assert(longestPalindromeSubsequence(text)==palindrome);
        vector<vector<bool>> allowed(n,vector<bool>(n));
        for(auto& row:allowed) for(int j=0;j<n;++j) row[j]=random()%2;
        vector<int> order(n); iota(order.begin(),order.end(),0);
        int permutations=0;
        do {
            bool valid=true;
            for(int i=1;i<n;++i) if(!allowed[order[i-1]][order[i]]) valid=false;
            permutations+=valid;
        } while(next_permutation(order.begin(),order.end()));
        assert(countHamiltonianOrders(allowed,97)==permutations%97);
        if(n) {
            vector<int> next(n),contribution(n);
            for(int i=0;i<n;++i) { next[i]=random()%n; contribution[i]=a[i]; }
            JumpSum jumps(next,contribution,100);
            for(int steps=0;steps<=100;++steps) {
                int u=0; long long sum=0;
                for(int step=0;step<steps;++step) { sum+=contribution[u]; u=next[u]; }
                assert(jumps.jump(0,steps)==make_pair(u,sum));
            }
        }
        FenwickMax fenwick(10); vector<int> plain(11);
        for(int i=0;i<30;++i) {
            int index=1+random()%10, v=random()%50;
            fenwick.update(index,v); plain[index]=max(plain[index],v);
            int bound=random()%11;
            assert(fenwick.query(bound)==*max_element(plain.begin(),plain.begin()+bound+1));
        }
    }
    int validNumbers=0;
    for(int n=1;n<=5000;++n) {
        string digits=to_string(n); bool valid=true;
        for(int i=1;i<(int)digits.size();++i) if(digits[i]==digits[i-1]) valid=false;
        validNumbers+=valid;
        assert(countNoAdjacentEqual(n)==validNumbers);
    }
    for(int eggs=1;eggs<=5;++eggs) {
        vector<vector<int>> dp(eggs+1,vector<int>(31));
        for(int f=1;f<=30;++f) dp[1][f]=f;
        for(int e=2;e<=eggs;++e) for(int f=1;f<=30;++f) {
            dp[e][f]=f;
            for(int first=1;first<=f;++first)
                dp[e][f]=min(dp[e][f],1+max(dp[e-1][first-1],dp[e][f-first]));
        }
        for(int f=0;f<=30;++f) assert(eggDropMoves(eggs,f)==dp[eggs][f]);
    }
    Matrix transition={{1,1},{1,0}}, power={{1,0},{0,1}};
    for(int k=0;k<30;++k) {
        assert(matrixPower(transition,k,997)==power);
        power=multiply(power,transition,997);
    }
    auto combination = [&](auto&& self,int coin,int remaining)->int {
        if(coin==4) return remaining==0;
        int ways=0;
        for(int c=0;c*coin<=remaining;++c) ways+=self(self,coin+1,remaining-c*coin);
        return ways;
    };
    auto permutation = [&](auto&& self,int remaining)->int {
        if(remaining==0) return 1;
        int ways=0;
        for(int c=1;c<=3 && c<=remaining;++c) ways+=self(self,remaining-c);
        return ways;
    };
    for(int target=0;target<=12;++target) {
        assert(countSums({1,2,3},target,997,false)==combination(combination,1,target)%997);
        assert(countSums({1,2,3},target,997,true)==permutation(permutation,target)%997);
    }
    cout << "DP handbook runtime assertions passed" << endl;
}
"""


class DPHandbookTests(unittest.TestCase):
    def test_compiled_templates_against_oracles(self):
        compiler = shutil.which("c++")
        self.assertIsNotNone(compiler, "A C++17 compiler is required")
        snippets = re.findall(r"```cpp\n(.*?)\n```", HANDBOOK.read_text(), re.S)
        headers = "algorithm array climits cstring functional iostream limits numeric queue random string utility vector"
        source = "".join(f"#include <{header}>\n" for header in headers.split())
        source += "#include <cassert>\nusing namespace std;\nconstexpr long long INF = 1LL << 60;\n"
        source += "\n".join(snippets) + HARNESS
        temporary_root = ROOT / ".agents"
        temporary_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="dp-runtime-", dir=temporary_root) as directory:
            cpp = Path(directory) / "templates.cc"
            executable = Path(directory) / "templates"
            cpp.write_text(source)
            subprocess.run(
                [compiler, "-std=c++17", "-pedantic-errors", "-fsanitize=undefined",
                 str(cpp), "-o", str(executable)],
                check=True, capture_output=True, text=True, timeout=60,
            )
            environment = dict(os.environ, UBSAN_OPTIONS="halt_on_error=1")
            result = subprocess.run(
                [str(executable)], check=True, capture_output=True, text=True,
                timeout=30, env=environment,
            )
            self.assertIn("runtime assertions passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
