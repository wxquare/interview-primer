"""Compile the basic-algorithm handbook and compare it with small exhaustive models."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
HANDBOOK = ROOT / "algorithms/01-基础算法.md"

HARNESS = r"""
string canonicalNumber(string digits) {
    auto first=digits.find_first_not_of('0');
    return first==string::npos?"0":digits.substr(first);
}

int bits(int mask) {
    int count=0;
    for(;mask;mask&=mask-1) ++count;
    return count;
}

int main() {
    CoordinateCompression<int> compression({30, 10, 30, 20});
    assert(compression.size() == 3 && compression.index(20) == 1);
    assert(compression.value(1) == 20);
    LinearBasis basis;
    basis.insert(3);
    basis.insert(5);
    assert(basis.maxXor() == 6 && basis.representable(6) && !basis.representable(1));
    assert(longestPalindromicSubstring("babad").size() == 3);
    assert(longestPalindromicSubstring("").empty());
    assert(zFunction("aaaa") == vector<int>({4, 3, 2, 1}));
    assert(zFunction("").empty());
    Matrix fibonacci{{1, 1}, {1, 0}};
    assert(matrixPower(fibonacci, 5, 1000000007LL)[0][1] == 5);
    assert(matrixPower(fibonacci, 0, 1) == Matrix(2, vector<long long>(2)));
    srand(20261223);
    mt19937 random(20261223);
    assert(!sortedTwoSum({},0) && threeSum({}).empty());
    vector<int> empty;assert(deduplicateSorted(empty)==0);
    assert(partitionThree(empty,0,0,0)==make_pair(0,0));
    assert(isSubsequence("","") && !isSubsequence("a",""));
    assert(anagramPositions("ab","")==vector<int>({0,1,2}));
    assert(minimumCover("abc","").empty() && minimumCover("","a").empty());
    assert(minimumNonnegativeWindow({},0)==0 && minimumNonnegativeWindow({0},0)==1);
    assert(exactlyDistinct({1,2},0)==0 && atMostDistinct({1},-1)==0);
    assert(isomorphic("","") && !isomorphic("ab","aa"));
    assert(!kthLargestQuick({},1) && !kthLargestQuick({1},0));
    assert(!kthLargestQuick({1},2) && largestConcatenation({0,0})=="0");
    assert(largestConcatenation({}).empty());
    assert(pairsLessThan({},0)==0 && bestTwoSegments({},0)==0);
    assert(totalPairDistance({})==0 && minimumBeanRemoval({})==0);
    assert(addDecimal("","")=="0");
    assert(addDecimal(string(100,'9'),"1")=="1"+string(100,'0'));
    assert(parseIntClamped("")==0 && parseIntClamped("   ")==0);
    assert(parseIntClamped("-2147483648")==INT_MIN);
    assert(parseIntClamped("2147483648")==INT_MAX);
    assert(parseIntClamped("-2147483649")==INT_MIN);
    assert(parseIntClamped("-+12")==0 && parseIntClamped("4193 with words")==4193);
    assert(parseIntClamped("words 4193")==0 && parseIntClamped("+0 123")==0);
    assert(parseIntClamped(string(100,'9'))==INT_MAX);
    assert(parseIntClamped("-"+string(100,'9'))==INT_MIN);
    assert(maximumOverlap({{1,2},{2,3}})==1 && maximumOverlap({{1,1}})==0);
    assert(cpuOrder({}).empty());
    assert(advanceCycles(0,LLONG_MAX,{0},{0})==make_pair(0,0LL));
    assert(minimumJumps({})==0 && minimumJumps({0})==0 && minimumJumps({0,1})==-1);
    assert(maximumCompatible({})==0 && minimumCandies({})==0);
    assert(maximumCourses({})==0 && minimumRefuels(1,0,{})==-1);
    assert(minimumRefuels(0,0,{})==0);
    assert(removeDigits("",0)=="0" && removeDigits("10",2)=="0");
    assert(smallestDistinct("").empty() && mostCompetitive({1,2},0).empty());
    assert(maximumSubsequenceGap("","")==0 && !maximumSubsequenceGap("","a"));
    assert(mergeSortInversions(empty)==0 && smallerToRight({}).empty());
    assert(importantReversePairs({INT_MAX,INT_MIN})==1);
    assert(rangeSumCount({},0,0)==0 && rangeSumCount({0},1,-1)==0);

    for(int trial=0;trial<220;++trial) {
        int n=random()%9;
        vector<int> nums(n);
        for(int& value:nums) value=(int)(random()%13)-6;
        auto sorted=nums;sort(sorted.begin(),sorted.end());
        long long target=(int)(random()%21)-10;
        bool pairExists=false;long long pairs=0,distances=0,inversions=0,important=0;
        vector<int> smaller(n);
        for(int i=0;i<n;++i) for(int j=i+1;j<n;++j) {
            pairExists=pairExists || 1LL*nums[i]+nums[j]==target;
            pairs+=1LL*nums[i]+nums[j]<target;
            distances+=llabs(1LL*nums[i]-nums[j]);
            inversions+=nums[i]>nums[j];
            important+=1LL*nums[i]>2LL*nums[j];
            smaller[i]+=nums[j]<nums[i];
        }
        auto answerPair=sortedTwoSum(sorted,target);assert(bool(answerPair)==pairExists);
        if(answerPair) assert(answerPair->first<answerPair->second &&
                             1LL*sorted[answerPair->first]+sorted[answerPair->second]==target);
        assert(pairsLessThan(nums,target)==pairs && totalPairDistance(nums)==distances);
        set<array<int,3>> triples;
        for(int i=0;i<n;++i) for(int j=i+1;j<n;++j) for(int k=j+1;k<n;++k)
            if(1LL*nums[i]+nums[j]+nums[k]==target) {
                array<int,3> triple={nums[i],nums[j],nums[k]};sort(triple.begin(),triple.end());
                triples.insert(triple);
            }
        auto actualTriples=threeSum(nums,target);
        assert((set<array<int,3>>(actualTriples.begin(),actualTriples.end())==triples));
        assert(actualTriples.size()==triples.size());
        auto dedup=sorted;int length=deduplicateSorted(dedup);
        auto unique=sorted;unique.erase(std::unique(unique.begin(),unique.end()),unique.end());
        assert(vector<int>(dedup.begin(),dedup.begin()+length)==unique);
        auto partitioned=nums;int pivot=(int)(random()%9)-4;
        auto [less,greater]=partitionThree(partitioned,0,n,pivot);
        for(int i=0;i<n;++i) assert(i<less?partitioned[i]<pivot:i<greater?partitioned[i]==pivot:partitioned[i]>pivot);
        sort(partitioned.begin(),partitioned.end());assert(partitioned==sorted);
        auto inserted=nums,quick=nums,merged=nums;
        insertionSort(inserted);quickSort(quick);
        assert(mergeSortInversions(merged)==inversions);
        assert(inserted==sorted && quick==sorted && merged==sorted);
        assert(smallerToRight(nums)==smaller && importantReversePairs(nums)==important);
        for(int k=1;k<=n;++k) assert(kthLargestQuick(nums,k)==sorted[n-k]);
        int low=(int)(random()%17)-8,high=(int)(random()%17)-8;
        long long rangeCount=0;int mod=1+random()%10;long long divisible=0;
        for(int l=0;l<n;++l) {
            long long sum=0;
            for(int r=l;r<n;++r) {sum+=nums[r];rangeCount+=low<=sum && sum<=high;divisible+=sum%mod==0;}
        }
        assert(rangeSumCount(nums,low,high)==rangeCount && divisibleSubarrays(nums,mod)==divisible);
        for(int k=-1;k<=5;++k) {
            long long atMost=0,exactly=0;
            for(int l=0;l<n;++l) {
                set<int> values;
                for(int r=l;r<n;++r) {values.insert(nums[r]);atMost+=(int)values.size()<=k;exactly+=(int)values.size()==k;}
            }
            assert(atMostDistinct(nums,k)==atMost && exactlyDistinct(nums,k)==exactly);
        }

        vector<int> positive(n);for(int i=0;i<n;++i) positive[i]=abs(nums[i]);
        int shortest=n+1;
        for(int l=0;l<n;++l) {
            long long sum=0;
            for(int r=l;r<n;++r) {sum+=positive[r];if(sum>=target) shortest=min(shortest,r-l+1);}
        }
        assert(minimumNonnegativeWindow(positive,target)==(shortest==n+1?0:shortest));
        long long beans=accumulate(positive.begin(),positive.end(),0LL);
        for(int keep=0;keep<=6;++keep) {
            long long removed=0;
            for(int value:positive) removed+=value<keep?value:value-keep;
            beans=min(beans,removed);
        }
        assert(minimumBeanRemoval(positive)==beans);
        vector<int> jumpDistance(n,-1);
        if(n) jumpDistance[0]=0;
        for(int i=0;i<n;++i) if(jumpDistance[i]>=0)
            for(int j=i+1;j<n && j<=i+positive[i];++j)
                if(jumpDistance[j]<0 || jumpDistance[j]>jumpDistance[i]+1)
                    jumpDistance[j]=jumpDistance[i]+1;
        assert(minimumJumps(positive)==(n?jumpDistance.back():0));
        auto positions=positive;sort(positions.begin(),positions.end());
        int width=random()%5,bestTwo=0;
        for(int a=-1;a<=7;++a) for(int b=-1;b<=7;++b) {
            int covered=0;
            for(int x:positions) covered+=(a<=x && x<=a+width) || (b<=x && x<=b+width);
            bestTwo=max(bestTwo,covered);
        }
        assert(bestTwoSegments(positions,width)==bestTwo);

        string text,pattern;
        for(int i=0;i<n;++i) text+='a'+random()%3;
        int m=random()%5;
        for(int i=0;i<m;++i) pattern+='a'+random()%3;
        vector<int> anagrams;int longest=0;
        auto sortedPattern=pattern;sort(sortedPattern.begin(),sortedPattern.end());
        for(int i=0;i+m<=n;++i) {
            auto sub=text.substr(i,m);sort(sub.begin(),sub.end());
            if(sub==sortedPattern) anagrams.push_back(i);
        }
        assert(anagramPositions(text,pattern)==anagrams);
        string cover;int coverLength=n+1;
        array<int,256> need{};for(unsigned char c:pattern) ++need[c];
        for(int l=0;l<n;++l) {
            set<char> uniqueCharacters;bool noRepeat=true;array<int,256> have{};
            for(int r=l;r<n;++r) {
                if(!uniqueCharacters.insert(text[r]).second) noRepeat=false;
                if(noRepeat) longest=max(longest,r-l+1);
                ++have[(unsigned char)text[r]];
                bool covers=true;for(int c=0;c<256;++c) if(have[c]<need[c]) covers=false;
                if(!pattern.empty() && covers && r-l+1<coverLength) {coverLength=r-l+1;cover=text.substr(l,coverLength);}
            }
        }
        assert(longestUniqueWindow(text)==longest && minimumCover(text,pattern)==cover);
        string other=text;
        for(char& c:other) c='a'+random()%4;
        map<char,char> forward,backward;bool bijection=true;
        for(int i=0;i<n;++i) {
            if(forward.count(text[i]) && forward[text[i]]!=other[i]) bijection=false;
            if(backward.count(other[i]) && backward[other[i]]!=text[i]) bijection=false;
            forward[text[i]]=other[i];backward[other[i]]=text[i];
        }
        assert(isomorphic(text,other)==bijection);
        optional<int> gap;
        optional<string> distinct;
        set<char> required(text.begin(),text.end());
        int k=random()%(n+1);optional<vector<int>> competitive;
        string digits;for(int i=0;i<n;++i) digits+='0'+random()%4;
        int removed=random()%(n+2);optional<string> minimumNumber;
        for(int mask=0;mask<(1<<n);++mask) {
            string sub;vector<int> indices,sequence;
            for(int i=0;i<n;++i) if(mask>>i&1) {sub+=text[i];indices.push_back(i);sequence.push_back(nums[i]);}
            if(sub==pattern) {
                int widest=0;for(int j=1;j<(int)indices.size();++j) widest=max(widest,indices[j]-indices[j-1]);
                gap=gap?max(*gap,widest):widest;
            }
            set<char> selected(sub.begin(),sub.end());
            if(selected==required && sub.size()==selected.size() && (!distinct || sub<*distinct)) distinct=sub;
            if(bits(mask)==k && (!competitive || sequence<*competitive)) competitive=sequence;
            if(removed<=n && bits(mask)==n-removed) {
                string number;for(int i=0;i<n;++i) if(mask>>i&1) number+=digits[i];
                number=canonicalNumber(number);
                if(!minimumNumber || make_pair(number.size(),number)<make_pair(minimumNumber->size(),*minimumNumber)) minimumNumber=number;
            }
        }
        assert(isSubsequence(pattern,text)==bool(gap));
        assert(maximumSubsequenceGap(text,pattern)==gap);
        assert(smallestDistinct(text)==*distinct && mostCompetitive(nums,k)==*competitive);
        assert(removeDigits(digits,removed)==(removed>=n?"0":*minimumNumber));
        vector<char> runs(text.begin(),text.end());string compressed;
        for(int start=0;start<n;) {
            int end=start+1;while(end<n && text[end]==text[start]) ++end;
            compressed+=text[start];if(end-start>1) compressed+=to_string(end-start);start=end;
        }
        int used=compressRuns(runs);assert(string(runs.begin(),runs.begin()+used)==compressed);
        long long first=random()%1000000,second=random()%1000000;
        assert(addDecimal("00"+to_string(first),"0"+to_string(second))==to_string(first+second));
        long long number=(long long)(int)random()*10;
        int clamped=static_cast<int>(min((long long)INT_MAX,max((long long)INT_MIN,number)));
        assert(parseIntClamped("  "+to_string(number)+"end")==clamped);

        vector<int> permutation=positive;
        sort(permutation.begin(),permutation.end());string concatenation;
        do {
            string candidate;for(int value:permutation) candidate+=to_string(value);
            concatenation=max(concatenation,candidate);
        } while(next_permutation(permutation.begin(),permutation.end()));
        if(n && concatenation[0]=='0') concatenation="0";
        assert(largestConcatenation(positive)==concatenation);

        vector<pair<int,int>> intervals,courses,stations,tasks;
        for(int i=0;i<n;++i) {
            int start=(int)(random()%9)-4;
            intervals.push_back({start,start+1+(int)(random()%4)});
            courses.push_back({1+(int)(random()%5),(int)(random()%20)});
            stations.push_back({(int)(random()%20),(int)(random()%8)});
            tasks.push_back({(int)(random()%16),(int)(random()%6)});
        }
        int maximum=0;
        for(int time=-4;time<=12;++time) {
            int active=0;for(auto [start,end]:intervals) active+=start<=time && time<end;
            maximum=max(maximum,active);
        }
        assert(maximumOverlap(intervals)==maximum);
        int compatible=0;
        for(int mask=0;mask<(1<<n);++mask) {
            vector<pair<int,int>> selected;
            for(int i=0;i<n;++i) if(mask>>i&1) selected.push_back(intervals[i]);
            sort(selected.begin(),selected.end());bool valid=true;
            for(int i=1;i<(int)selected.size();++i) if(selected[i-1].second>selected[i].first) valid=false;
            if(valid) compatible=max(compatible,(int)selected.size());
        }
        assert(maximumCompatible(intervals)==compatible);
        vector<int> taskOrder;vector<bool> done(n);long long time=0;
        while((int)taskOrder.size()<n) {
            int chosen=-1;
            for(int i=0;i<n;++i) if(!done[i] && tasks[i].first<=time &&
                (chosen==-1 || make_pair(tasks[i].second,i)<make_pair(tasks[chosen].second,chosen))) chosen=i;
            if(chosen==-1) {++time;continue;}
            done[chosen]=true;taskOrder.push_back(chosen);time+=tasks[chosen].second;
        }
        assert(cpuOrder(tasks)==taskOrder);
        int optimumCourses=0;
        auto schedule=[&](auto&& self,int mask,int elapsed)->void {
            optimumCourses=max(optimumCourses,bits(mask));
            for(int i=0;i<n;++i) if(!(mask>>i&1) && elapsed+courses[i].first<=courses[i].second)
                self(self,mask|(1<<i),elapsed+courses[i].first);
        };
        schedule(schedule,0,0);assert(maximumCourses(courses)==optimumCourses);
        sort(stations.begin(),stations.end());
        int destination=random()%26,startFuel=random()%8,optimumRefuels=n+1;
        for(int mask=0;mask<(1<<n);++mask) {
            long long reach=startFuel;bool valid=true;
            for(int i=0;i<n;++i) if(mask>>i&1) {
                if(stations[i].first>reach) valid=false;
                reach+=stations[i].second;
            }
            if(valid && reach>=destination) optimumRefuels=min(optimumRefuels,bits(mask));
        }
        assert(minimumRefuels(destination,startFuel,stations)==(optimumRefuels==n+1?-1:optimumRefuels));
        if(n && n<=5) {
            vector<int> candy(n);long long optimum=LLONG_MAX;
            auto allocate=[&](auto&& self,int i,long long total)->void {
                if(total>=optimum) return;
                if(i==n) {optimum=total;return;}
                for(int value=1;value<=n;++value) {
                    if(i && ((nums[i]>nums[i-1] && value<=candy[i-1]) ||
                             (nums[i]<nums[i-1] && value>=candy[i-1]))) continue;
                    candy[i]=value;self(self,i+1,total+value);
                }
            };
            allocate(allocate,0,0);assert(minimumCandies(nums)==optimum);
        }
        if(n) {
            vector<int> next(n);vector<long long> reward(n);
            for(int i=0;i<n;++i) {next[i]=random()%n;reward[i]=(int)(random()%11)-5;}
            int steps=random()%500,state=random()%n,expected=state;long long total=0;
            for(int i=0;i<steps;++i) {total+=reward[expected];expected=next[expected];}
            assert(advanceCycles(state,steps,next,reward)==make_pair(expected,total));
        }
    }
    string bytes;bytes.push_back(static_cast<char>(255));bytes+='a';bytes.push_back(static_cast<char>(255));
    assert(longestUniqueWindow(bytes)==2);
    assert(anagramPositions(bytes,string(1,static_cast<char>(255)))==vector<int>({0,2}));
    assert(minimumCover(bytes,string(1,static_cast<char>(255)))==string(1,static_cast<char>(255)));
    vector<int> extremes={INT_MIN,INT_MAX,0,INT_MIN,INT_MAX};
    auto expected=extremes;sort(expected.begin(),expected.end());quickSort(extremes);assert(extremes==expected);
    assert((threeSum({INT_MIN,INT_MAX,1})==vector<array<int,3>>({{INT_MIN,1,INT_MAX}})));
    assert(totalPairDistance({INT_MIN,INT_MAX})==4294967295LL);
    vector<int> same(20000,7);quickSort(same);assert(kthLargestQuick(same,123)==7);

    assert(largestConcatenation({3,30,34,5,9})=="9534330");
    assert(largestConcatenation({121,12})=="12121");
    assert(minimumBeanRemoval({INT_MAX,INT_MAX})==0);
    assert(cpuOrder({{INT_MAX-1,INT_MAX},{INT_MAX,1}})==vector<int>({0,1}));
    assert(maximumCourses({{INT_MAX,INT_MAX},{INT_MAX,INT_MAX}})==1);
    vector<int> subrange={99,3,1,2,3,-99};
    auto equal=partitionThree(subrange,1,5,2);
    assert(subrange.front()==99 && subrange.back()==-99);
    for(int i=1;i<equal.first;++i) assert(subrange[i]<2);
    for(int i=equal.first;i<equal.second;++i) assert(subrange[i]==2);
    for(int i=equal.second;i<5;++i) assert(subrange[i]>2);
    vector<int> zeroes(100000,0);
    assert(rangeSumCount(zeroes,0,0)==5000050000LL);
    assert(atMostDistinct(zeroes,1)==5000050000LL);
    assert(divisibleSubarrays(zeroes,1)==5000050000LL);
    vector<int> descending(100000);
    iota(descending.rbegin(),descending.rend(),0);
    assert(mergeSortInversions(descending)==4999950000LL);
    assert(is_sorted(descending.begin(),descending.end()));
    assert(importantReversePairs(vector<int>(100000,-1))==4999950000LL);

    cout << "Basic algorithm handbook runtime assertions passed" << endl;
}
"""


class BasicAlgorithmHandbookTests(unittest.TestCase):
    def test_compiled_templates_against_oracles(self):
        compiler = shutil.which("c++")
        self.assertIsNotNone(compiler, "A C++17 compiler is required")
        snippets = re.findall(r"```cpp\n(.*?)\n```", HANDBOOK.read_text(), re.S)
        source = "#include <cassert>\n#include <iostream>\n#include <random>\n"
        source += "\n".join(snippets) + HARNESS
        temporary_root = ROOT / ".agents"
        temporary_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="basic-algorithm-runtime-", dir=temporary_root) as directory:
            cpp = Path(directory) / "templates.cc"
            executable = Path(directory) / "templates"
            cpp.write_text(source)
            compiled = subprocess.run(
                [compiler, "-std=c++17", "-pedantic-errors", "-fsanitize=undefined",
                 str(cpp), "-o", str(executable)],
                check=False, capture_output=True, text=True, timeout=60,
            )
            self.assertEqual(compiled.returncode, 0, compiled.stdout + compiled.stderr)
            result = subprocess.run(
                [str(executable)], check=False, capture_output=True, text=True, timeout=60,
                env=dict(os.environ, UBSAN_OPTIONS="halt_on_error=1"),
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("runtime assertions passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
