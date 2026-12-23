"""Run the handbook's actual C++ snippets against independent small oracles."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
HANDBOOK = ROOT / "algorithm-interview/templates/4-搜索.md"

HARNESS = r"""
template <typename T>
set<T> asSet(const vector<T>& values) {
    set<T> result(values.begin(), values.end());
    assert(result.size() == values.size());
    return result;
}

void verifyGrid(const vector<vector<int>>& grid) {
    int rows = grid.size(), columns = grid[0].size(), n = rows * columns;
    vector<vector<int>> distance(n, vector<int>(n, 1000));
    for (int r = 0; r < rows; ++r) for (int c = 0; c < columns; ++c) {
        if (!grid[r][c]) continue;
        int u = r * columns + c;
        distance[u][u] = 0;
        for (int v = 0; v < n; ++v)
            if (grid[v / columns][v % columns] &&
                abs(r - v / columns) + abs(c - v % columns) == 1)
                distance[u][v] = 1;
    }
    for (int k = 0; k < n; ++k) for (int u = 0; u < n; ++u) for (int v = 0; v < n; ++v)
        distance[u][v] = min(distance[u][v], distance[u][k] + distance[k][v]);
    int components = 0;
    vector<bool> assigned(n);
    vector<pair<int,int>> starts;
    for (int u = 0; u < n; ++u) {
        if (!grid[u / columns][u % columns]) continue;
        if (!assigned[u]) {
            ++components;
            for (int v = 0; v < n; ++v) if (distance[u][v] < 1000) assigned[v] = true;
        }
        int r = u / columns, c = u % columns;
        if (r == 0 || c == 0 || r == rows - 1 || c == columns - 1)
            starts.push_back({r,c});
    }
    if (!starts.empty()) starts.push_back(starts[0]);
    assert(countIslands(grid) == components);
    auto actual = gridDistances(grid, starts);
    auto enclosed = enclosedCells(grid);
    for (int u = 0; u < n; ++u) {
        int best = 1000;
        for (auto [r,c] : starts) best = min(best, distance[r * columns + c][u]);
        assert(actual[u / columns][u % columns] == (best == 1000 ? -1 : best));
        assert(enclosed[u / columns][u % columns] ==
               (grid[u / columns][u % columns] && best == 1000));
    }
}

void verifyGraph(mt19937& random) {
    int n = 1 + random() % 6;
    vector<vector<int>> graph(n);
    vector<vector<pair<int,int>>> weighted(n);
    vector<vector<int>> steps(n, vector<int>(n, 1000));
    vector<vector<long long>> costs(n, vector<long long>(n, SEARCH_INF));
    for (int u = 0; u < n; ++u) {
        steps[u][u] = 0; costs[u][u] = 0;
        for (int v = 0; v < n; ++v) if (random() % 3 == 0) {
            int w = 1 + random() % 4;
            graph[u].push_back(v); weighted[u].push_back({v,w});
            steps[u][v] = min(steps[u][v], 1);
            costs[u][v] = min(costs[u][v], (long long)w);
        }
    }
    for (int k = 0; k < n; ++k) for (int u = 0; u < n; ++u) for (int v = 0; v < n; ++v) {
        steps[u][v] = min(steps[u][v], steps[u][k] + steps[k][v]);
        if (costs[u][k] != SEARCH_INF && costs[k][v] != SEARCH_INF)
            costs[u][v] = min(costs[u][v], costs[u][k] + costs[k][v]);
    }
    for (int start = 0; start < n; ++start) {
        auto [dist,parent] = bfsStates(graph, {start,start});
        for (int target = 0; target < n; ++target) {
            int expected = steps[start][target] == 1000 ? -1 : steps[start][target];
            assert(dist[target] == expected);
            assert(bidirectionalBfs(graph,start,target) == expected);
            assert(iterativeDeepening(graph,start,target,n-1) == expected);
            if (dist[target] >= 0) {
                int count = 0, u = target;
                while (parent[u] != -1) {
                    int p = parent[u];
                    assert(find(graph[p].begin(),graph[p].end(),u) != graph[p].end());
                    u = p; ++count; assert(count < n);
                }
                assert(u == start && count == dist[target]);
            }
            vector<long long> heuristic(n);
            for (int u = 0; u < n; ++u)
                if (costs[u][target] != SEARCH_INF)
                    heuristic[u] = random() % (costs[u][target] + 1);
            long long best = costs[start][target] == SEARCH_INF ? -1 : costs[start][target];
            assert(aStar(weighted,start,target,heuristic) == best);
            assert(idaStar(weighted,start,target,heuristic,30) == best);
            if (best > 0) assert(idaStar(weighted,start,target,heuristic,best-1) == -1);
        }
    }
    auto [multi,parent] = bfsStates(graph,{0,n-1});
    for (int v = 0; v < n; ++v) {
        int best = min(steps[0][v],steps[n-1][v]);
        assert(multi[v] == (best == 1000 ? -1 : best));
    }
}

int main() {
    assert(binarySearch({},0) == -1);
    assert(equalRange({},0) == make_pair(-1,-1));
    assert(!searchFlatMatrix({},1) && !searchSortedMatrix({{}},1));
    assert(!searchRotated({},0) && !rotatedMinimum({}) && peakIndex({}) == -1);
    assert(!firstFeasible(4,3,[](long long){ return true; }));
    assert(!lastFeasible(0,4,[](long long){ return false; }));
    long long maximum = numeric_limits<long long>::max();
    assert(firstFeasible(0,maximum,[&](long long x){return x == maximum;}) == maximum);
    assert(lastFeasible(0,maximum,[](long long){return true;}) == maximum);
    assert(firstFeasible(0,maximum,[](long long){return true;}) == 0);
    assert(lastFeasible(0,maximum,[](long long x){return x == 0;}) == 0);
    assert(countIslands({}) == 0 && gridDistances({},{}).empty());
    assert(bfsStates({},{}).first.empty());
    assert(gridDistances({{0}},{{0,0}})[0][0] == -1);
    assert(nearestAllBuildings({}) == -1);
    assert(nearestAllBuildings({{0}}) == 0);
    assert(nearestAllBuildings({{1,1,0}}) == -1);
    assert(nearestAllBuildings({{1,0,2,0,1},{0,0,0,0,0},{0,0,1,0,0}}) == 7);
    assert(closestSubsetDifference({},-5) == 5);
    assert(!partitionEqualBuckets({},1) && !partitionEqualBuckets({1},0));
    assert(partitionEqualBuckets({0,0},2));
    assert(uniqueSubsets({}) == vector<vector<int>>({{}}));
    assert(uniquePermutations({}) == vector<vector<int>>({{}}));
    assert(combinationSums({},0,false) == vector<vector<int>>({{}}));
    assert(wordExists({},"") && !wordExists({},"a"));
    assert(palindromePartitions("") == vector<vector<string>>({{}}));
    assert(generateParentheses(0) == vector<string>({""}));

    // The best path reopens vertex 1 under an admissible, inconsistent heuristic.
    vector<vector<pair<int,int>>> reopen={{{1,4},{2,1}},{{3,4}},{{1,1}}, {}};
    assert(aStar(reopen,0,3,{0,0,5,0}) == 6);
    assert(aStar({{{0,0},{1,0}},{{0,0}}},0,1,{0,0}) == 0);
    assert(iterativeDeepening({{1},{}},0,1,0) == -1);
    assert(idaStar({{}},0,0,{0},0) == 0);

    mt19937 random(20261223);
    for (int trial = 0; trial < 200; ++trial) {
        int n = random() % 8;
        vector<int> nums(n);
        for (int& value : nums) value = (int)(random() % 9) - 4;
        auto sorted = nums; sort(sorted.begin(),sorted.end());
        for (int target = -6; target <= 6; ++target) {
            int lower = lower_bound(sorted.begin(),sorted.end(),target) - sorted.begin();
            int upper = upper_bound(sorted.begin(),sorted.end(),target) - sorted.begin();
            assert(boundIndex(sorted,target) == lower && boundIndex(sorted,target,true) == upper);
            assert(binarySearch(sorted,target) == (lower < upper ? lower : -1));
            assert(equalRange(sorted,target) ==
                   (lower < upper ? make_pair(lower,upper-1) : make_pair(-1,-1)));
        }
        auto rotated = sorted;
        if (n) rotate(rotated.begin(),rotated.begin()+random()%n,rotated.end());
        for (int target=-6;target<=6;++target)
            assert(searchRotated(rotated,target) == binary_search(sorted.begin(),sorted.end(),target));
        assert(rotatedMinimum(rotated) == (n ? optional<int>(sorted[0]) : nullopt));
        vector<int> slopes = nums;
        for(int i=1;i<n;++i) if(slopes[i]==slopes[i-1]) ++slopes[i];
        if(n) {
            int peak=peakIndex(slopes);
            assert((peak==0 || slopes[peak]>slopes[peak-1]) &&
                   (peak==n-1 || slopes[peak]>slopes[peak+1]));
        }
        for(int threshold=0;threshold<=11;++threshold) {
            auto first=firstFeasible(0,10,[&](long long x){return x>=threshold;});
            assert(first == (threshold<=10 ? optional<long long>(threshold) : nullopt));
            auto last=lastFeasible(0,10,[&](long long x){return x<threshold;});
            assert(last == (threshold ? optional<long long>(min(10,threshold-1)) : nullopt));
        }
        int rows=1+random()%4, columns=1+random()%4;
        vector<vector<int>> matrix(rows,vector<int>(columns));
        for(int r=0;r<rows;++r) for(int c=0;c<columns;++c)
            matrix[r][c]=r*columns+c;
        for(int target=-1;target<=rows*columns;++target) {
            bool found=target>=0 && target<rows*columns;
            assert(searchFlatMatrix(matrix,target)==found);
            assert(searchSortedMatrix(matrix,target)==found);
        }
        for(int r=0;r<rows;++r) for(int c=0;c<columns;++c) matrix[r][c]=r+c;
        for(int target=-1;target<=rows+columns;++target)
            assert(searchSortedMatrix(matrix,target)==(target>=0 && target<=rows+columns-2));

        set<vector<int>> subsets;
        long long goal=(int)(random()%31)-15, best=SEARCH_INF;
        for(int mask=0;mask<(1<<n);++mask) {
            vector<int> sub; long long sum=0;
            for(int i=0;i<n;++i) if(mask>>i&1) {sub.push_back(nums[i]);sum+=nums[i];}
            sort(sub.begin(),sub.end()); subsets.insert(sub);
            best=min(best,llabs(goal-sum));
        }
        assert(asSet(uniqueSubsets(nums))==subsets);
        assert(closestSubsetDifference(nums,goal)==best);
        set<vector<int>> permutations;
        do { permutations.insert(sorted); } while(next_permutation(sorted.begin(),sorted.end()));
        assert(asSet(uniquePermutations(nums))==permutations);
        auto original=nums;
        uniqueSubsets(nums); uniquePermutations(nums);
        assert(nums==original);

        vector<int> positive(n);
        for(int& value:positive) value=1+random()%5;
        int target=random()%10;
        set<vector<int>> combinations;
        for(int mask=0;mask<(1<<n);++mask) {
            vector<int> sub;int sum=0;
            for(int i=0;i<n;++i) if(mask>>i&1) {sub.push_back(positive[i]);sum+=positive[i];}
            if(sum==target) {sort(sub.begin(),sub.end());combinations.insert(sub);}
        }
        assert(asSet(combinationSums(positive,target,false))==combinations);
        sort(positive.begin(),positive.end());
        positive.erase(unique(positive.begin(),positive.end()),positive.end());
        combinations.clear(); vector<int> path;
        auto enumerate = [&](auto&& self,int index,int remaining)->void {
            if(index==(int)positive.size()) {
                if(remaining==0) combinations.insert(path);
                return;
            }
            int size=path.size();
            for(int count=0;count*positive[index]<=remaining;++count) {
                path.resize(size); path.insert(path.end(),count,positive[index]);
                self(self,index+1,remaining-count*positive[index]);
            }
            path.resize(size);
        };
        enumerate(enumerate,0,target);
        assert(asSet(combinationSums(positive,target,true))==combinations);

        vector<int> buckets(n);
        for(int& value:buckets) value=random()%5;
        int k=1+random()%3; bool possible=false;
        vector<int> loads(k),sizes(k);
        auto assignments = [&](auto&& self,int index)->void {
            if(index==n) {
                bool valid=true;
                for(int b=0;b<k;++b) if(sizes[b]==0 || loads[b]!=loads[0]) valid=false;
                possible=possible||valid;return;
            }
            for(int b=0;b<k;++b) {
                loads[b]+=buckets[index];++sizes[b];self(self,index+1);
                loads[b]-=buckets[index];--sizes[b];
            }
        };
        assignments(assignments,0);
        assert(partitionEqualBuckets(buckets,k)==possible);

        string text;
        for(int i=0;i<n;++i) text+='a'+random()%2;
        set<vector<string>> partitions;
        if(n==0) partitions.insert(vector<string>{});
        else for(int cuts=0;cuts<(1<<(n-1));++cuts) {
            vector<string> pieces;int begin=0;bool valid=true;
            for(int end=0;end<n;++end) if(end==n-1 || (cuts>>end&1)) {
                string piece=text.substr(begin,end-begin+1), reversePiece=piece;
                reverse(reversePiece.begin(),reversePiece.end());
                if(piece!=reversePiece) valid=false;
                pieces.push_back(piece);begin=end+1;
            }
            if(valid) partitions.insert(pieces);
        }
        assert(asSet(palindromePartitions(text))==partitions);

        vector<string> board(2,string(3,'a'));
        for(auto& row:board) for(char& c:row) c='a'+random()%2;
        int length=random()%8;
        string word;
        for(int i=0;i<length;++i) word+='a'+random()%2;
        set<string> spelled;
        if(length==0) spelled.insert("");
        auto walks = [&](auto&& self,int u,int mask,string value)->void {
            value+=board[u/3][u%3];
            if((int)value.size()==length) {spelled.insert(value);return;}
            for(int v=0;v<6;++v)
                if(!(mask>>v&1) && abs(u/3-v/3)+abs(u%3-v%3)==1)
                    self(self,v,mask|(1<<v),value);
        };
        if(length>0) for(int start=0;start<6;++start) walks(walks,start,1<<start,"");
        auto saved=board;
        assert(wordExists(board,word)==(spelled.count(word)!=0));
        assert(wordExists(board,word)==(spelled.count(word)!=0) && board==saved);

        vector<vector<int>> buildings(2,vector<int>(3));
        for(auto& row:buildings) for(int& cell:row) cell=random()%3;
        vector<vector<int>> metric(6,vector<int>(6,1000));
        vector<int> sources;
        for(int u=0;u<6;++u) {
            metric[u][u]=0;
            if(buildings[u/3][u%3]==1) sources.push_back(u);
            for(int v=0;v<6;++v)
                if(abs(u/3-v/3)+abs(u%3-v%3)==1 &&
                   buildings[u/3][u%3]==0 && buildings[v/3][v%3]!=2)
                    metric[u][v]=1;
        }
        // Buildings may be reached as destinations, never used as intermediate nodes.
        for(int k=0;k<6;++k) if(buildings[k/3][k%3]==0)
            for(int u=0;u<6;++u) for(int v=0;v<6;++v)
                metric[u][v]=min(metric[u][v],metric[u][k]+metric[k][v]);
        long long location=SEARCH_INF;
        for(int u=0;u<6;++u) if(buildings[u/3][u%3]==0) {
            bool valid=true;long long sum=0;
            for(int source:sources) {
                if(metric[u][source]==1000) valid=false;
                sum+=metric[u][source];
            }
            if(valid) location=min(location,sum);
        }
        assert(nearestAllBuildings(buildings)==(location==SEARCH_INF ? -1 : location));

        verifyGraph(random);
    }
    for(int mask=0;mask<(1<<9);++mask) {
        vector<vector<int>> grid(3,vector<int>(3));
        for(int u=0;u<9;++u) grid[u/3][u%3]=mask>>u&1;
        verifyGrid(grid);
    }
    for(int n=0;n<=6;++n) {
        set<string> expected;
        for(int mask=0;mask<(1<<(2*n));++mask) {
            int balance=0;bool valid=true;string text;
            for(int i=0;i<2*n;++i) {
                bool open=mask>>i&1;balance+=open?1:-1;text+=open?'(':')';
                if(balance<0) valid=false;
            }
            if(valid && balance==0) expected.insert(text);
        }
        assert(asSet(generateParentheses(n))==expected);
    }
    for(int n=0;n<=8;++n) {
        vector<int> positions(n);iota(positions.begin(),positions.end(),0);
        long long count=0;
        do {
            bool valid=true;
            for(int r=0;r<n;++r) for(int s=0;s<r;++s)
                if(abs(positions[r]-positions[s])==r-s) valid=false;
            count+=valid;
        } while(next_permutation(positions.begin(),positions.end()));
        assert(countQueens(n)==count);
    }

    // Materialize the 2x3 sliding puzzle only in the test oracle.
    vector<string> states;
    string state="012345";
    do { states.push_back(state); } while(next_permutation(state.begin(),state.end()));
    vector<vector<int>> puzzle(states.size());
    vector<vector<pair<int,int>>> weightedPuzzle(states.size());
    vector<long long> manhattan(states.size());
    int goal=lower_bound(states.begin(),states.end(),string("123450"))-states.begin();
    for(int u=0;u<(int)states.size();++u) {
        int zero=states[u].find('0');
        for(int next=0;next<6;++next) if(abs(zero/3-next/3)+abs(zero%3-next%3)==1) {
            string moved=states[u]; swap(moved[zero],moved[next]);
            int v=lower_bound(states.begin(),states.end(),moved)-states.begin();
            puzzle[u].push_back(v); weightedPuzzle[u].push_back({v,1});
        }
        for(int position=0;position<6;++position) if(states[u][position]!='0') {
            int expected=states[u][position]-'1';
            manhattan[u]+=abs(position/3-expected/3)+abs(position%3-expected%3);
        }
    }
    auto distance=bfsStates(puzzle,{goal}).first;
    int sampled=0;
    for(int start=0;start<(int)states.size();++start) {
        if(distance[start]>=0 && distance[start]<=7) {
            assert(aStar(weightedPuzzle,start,goal,manhattan)==distance[start]);
            assert(idaStar(weightedPuzzle,start,goal,manhattan,7)==distance[start]);
            assert(iterativeDeepening(puzzle,start,goal,7)==distance[start]);
            ++sampled;
        }
    }
    assert(sampled>10);
    int unreachable=0;
    while(distance[unreachable]>=0) ++unreachable;
    assert(aStar(weightedPuzzle,unreachable,goal,manhattan)==-1);
    assert(idaStar(weightedPuzzle,unreachable,goal,manhattan,7)==-1);
    assert(binarySearch({INT_MIN,INT_MAX},INT_MAX)==1);
    assert(equalRange({INT_MIN,INT_MIN,INT_MAX},INT_MIN)==make_pair(0,1));

    cout << "Search handbook runtime assertions passed" << endl;
}
"""


class SearchHandbookTests(unittest.TestCase):
    def test_compiled_templates_against_oracles(self):
        compiler = shutil.which("c++")
        self.assertIsNotNone(compiler, "A C++17 compiler is required")
        snippets = re.findall(r"```cpp\n(.*?)\n```", HANDBOOK.read_text(), re.S)
        source = "#include <cassert>\n#include <climits>\n#include <iostream>\n#include <random>\n"
        source += "\n".join(snippets) + HARNESS
        temporary_root = ROOT / ".agents"
        temporary_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="search-runtime-", dir=temporary_root) as directory:
            cpp = Path(directory) / "templates.cc"
            executable = Path(directory) / "templates"
            cpp.write_text(source)
            subprocess.run(
                [compiler, "-std=c++17", "-pedantic-errors", "-fsanitize=undefined",
                 str(cpp), "-o", str(executable)],
                check=True, capture_output=True, text=True, timeout=60,
            )
            result = subprocess.run(
                [str(executable)], check=True, capture_output=True, text=True, timeout=60,
                env=dict(os.environ, UBSAN_OPTIONS="halt_on_error=1"),
            )
            self.assertIn("runtime assertions passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
