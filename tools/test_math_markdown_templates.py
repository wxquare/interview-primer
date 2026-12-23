"""Exercise the math handbook snippets, including exact random-choice mappings."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
HANDBOOK = ROOT / "algorithm-interview/templates/3-数学.md"

RANDOM_DRIVER = r"""
vector<int> scriptedDraws;
size_t drawPosition = 0;
void setDraws(vector<int> draws) {
    scriptedDraws = move(draws);
    drawPosition = 0;
}
int controlledRand() {
    if (drawPosition < scriptedDraws.size()) return scriptedDraws[drawPosition++];
    return std::rand();
}
#define rand controlledRand
"""

HARNESS = r"""
long long bruteUnion(const vector<array<int,4>>& rectangles) {
    long long area=0;
    for(int x=-4;x<5;++x) for(int y=-4;y<5;++y) {
        bool covered=false;
        for(auto r:rectangles)
            if(r[0]<=x && x<r[2] && r[1]<=y && y<r[3]) covered=true;
        area+=covered;
    }
    return area;
}

long long bruteDiameter(const vector<pair<int,int>>& points) {
    long long best=0;
    for(auto [x,y]:points) for(auto [u,v]:points)
        best=max(best,llabs(1LL*x-u)+llabs(1LL*y-v));
    return best;
}

int main() {
    assert(!isPrime(-7) && !isPrime(0) && !isPrime(1));
    assert(sieve(-1).empty() && sieve(1).empty());
    assert(buildSpf(0)==vector<int>({0}));
    assert(factorizeArrayByTrial({}).empty());
    assert(factorizeArrayBySpf({},buildSpf(0)).empty());
    auto spf=buildSpf(1000);
    vector<int> values(1000);iota(values.begin(),values.end(),1);
    auto trial=factorizeArrayByTrial(values), table=factorizeArrayBySpf(values,spf);
    assert(trial==table);
    for(int n=1;n<=1000;++n) {
        bool prime=n>=2;
        for(int d=2;d<n;++d) if(n%d==0) prime=false;
        assert(isPrime(n)==prime);
        long long product=1;
        for(auto [p,e]:trial[n-1]) {
            assert(isPrime(p));
            for(int count=0;count<e;++count) product*=p;
        }
        assert(product==n);
        auto primes=sieve(n);
        assert((find(primes.begin(),primes.end(),n)!=primes.end())==prime);
    }
    assert(gcdMagnitude(LLONG_MIN,0)==(uint64_t{1}<<63));
    assert(gcdMagnitude(LLONG_MIN,LLONG_MIN)==(uint64_t{1}<<63));
    assert(lcmChecked(LLONG_MIN,0)==0);
    assert(!lcmChecked(LLONG_MIN,1));
    assert(!lcmChecked(LLONG_MAX,2));
    for(int a=-30;a<=30;++a) for(int b=-30;b<=30;++b) {
        int divisor=std::gcd(a,b);
        assert(gcdMagnitude(a,b)==(uint64_t)divisor);
        long long expected=a==0 || b==0 ? 0 : llabs(1LL*a/divisor*b);
        assert(lcmChecked(a,b)==expected);
    }
    for(int prime:{2,3,5,7}) {
        long long count=0;
        for(int n=0;n<=100;++n) {
            if(n>0) for(int value=n;value%prime==0;value/=prime) ++count;
            assert(factorialPrimeExponent(n,prime)==count);
        }
    }
    for(int mod=1;mod<=50;++mod) for(int base=-10;base<=10;++base) {
        long long expected=1%mod;
        for(int e=0;e<=20;++e) {
            assert(modPow(base,e,mod)==expected);
            expected=normalizeMod(expected*base,mod);
        }
        for(int e=0;e<=99;++e) {
            vector<int> digits={e/10,e%10};
            assert(decimalExponentPow(base,digits,mod)==modPow(base,e,mod));
        }
    }
    assert(modPow(LLONG_MIN,0,1)==0);
    assert(modPow(LLONG_MIN,2,INT_MAX)==4);
    for(int mod=2;mod<=100;++mod) for(int a=-100;a<=100;++a) {
        auto inverse=modInverse(a,mod);
        optional<long long> expected;
        for(int x=0;x<mod;++x) if(normalizeMod(1LL*a*x,mod)==1) expected=x;
        assert(inverse==expected);
        if(isPrime(mod)) assert(fermatInverse(a,mod)==expected);
    }
    assert(!modInverse(1,1) && !modInverse(6,12));
    assert(realPow(2,INT_MIN)==0);
    for(int base=-4;base<=4;++base) for(int e=-10;e<=10;++e) {
        if(base==0 && e<0) continue;
        double expected=pow((double)base,e), actual=realPow(base,e);
        assert(abs(expected-actual)<=1e-10*max(1.0,abs(expected)));
    }
    bool threw=false;
    try {realPow(0,-1);} catch(const invalid_argument&) {threw=true;}
    assert(threw);
    for(int k=1;k<=150;++k) {
        set<int> seen;int remainder=0, length=-1;
        for(int step=1;step<=k+1;++step) {
            remainder=(remainder*10+1)%k;
            if(remainder==0) {length=step;break;}
            if(!seen.insert(remainder).second) break;
        }
        assert(repunitLength(k)==length);
    }
    assert(combSmall(66,33)==7219428434016265740LL);
    assert(!combSmall(67,33));
    assert(combSmall(LLONG_MAX,1)==LLONG_MAX);
    assert(!combSmall(LLONG_MAX,2));
    vector<vector<long long>> pascal(51,vector<long long>(51));
    pascal[0][0]=1;
    for(int n=1;n<=50;++n) {
        pascal[n][0]=1;
        for(int k=1;k<=n;++k) pascal[n][k]=pascal[n-1][k-1]+pascal[n-1][k];
    }
    CombPrimeMod combinations(50,101);
    for(int n=0;n<=50;++n) for(int k=-1;k<=n+1;++k) {
        long long expected=k<0 || k>n ? 0 : pascal[n][k];
        assert(combSmall(n,k)==expected);
        assert(combinations.choose(n,k)==expected%101);
        for(int mod:{1,2,7,10,12,101}) {
            assert(combPascal(n,k,mod)==expected%mod);
            if(mod>1) {
                auto result=combByInverse(n,k,mod);
                if(result) assert(*result==expected%mod);
            }
        }
    }
    assert(!combByInverse(5,2,12));
    assert(combPascal(5,2,12)==10);
    assert(CombPrimeMod(0,2).choose(0,0)==1);
    long long ones=0;string sequence;
    for(int n=0;n<=10000;++n) {
        string text=to_string(n);ones+=count(text.begin(),text.end(),'1');
        assert(countDigitOne(n)==ones);
        if(n>0) sequence+=text;
    }
    for(int n=1;n<=20000;++n) assert(nthDigit(n)==sequence[n-1]-'0');
    assert(countDigitOne(1000000000000000000LL)==1800000000000000001LL);
    for(int base=2;base<=36;++base) for(int n=0;n<1000;n+=7) {
        string digits=toBase(n,base);long long restored=0;
        for(char c:digits) restored=restored*base+(c<='9'?c-'0':c-'A'+10);
        assert(restored==n);
    }
    assert(singleNumberIII({0,0x80000000U})==make_pair(uint32_t{0x80000000U},uint32_t{0}));
    assert(singleAmongTriples({0xFFFFFFFFU,7,7,7})==0xFFFFFFFFU);
    assert(!isPowerOfTwo(0) && isPowerOfTwo(uint32_t{1}<<31));
    for(uint32_t mask=0;mask<256;++mask) {
        set<uint32_t> expected;
        for(uint32_t sub=0;sub<256;++sub) if((sub&mask)==sub) expected.insert(sub);
        auto actual=submasks(mask);
        assert(set<uint32_t>(actual.begin(),actual.end())==expected);
        assert(actual.size()==expected.size());
    }

    mt19937 random(20261223);
    for(int t=0;t<200;++t) {
        int n=random()%9;
        vector<uint32_t> nums(n);
        for(auto& x:nums) x=random();
        uint32_t best=0;
        for(int i=0;i<n;++i) for(int j=0;j<i;++j) best=max(best,nums[i]^nums[j]);
        assert(maximumXor(nums)==best);
        uint32_t x=random(), reversed=0;int bits=0;
        for(int bit=0;bit<32;++bit) {
            bits+=(x>>bit)&1;
            reversed|=((x>>bit)&1)<<(31-bit);
        }
        assert(popcountManual(x)==bits && reverseBits(x)==reversed);
        uint32_t first=random(), second=random();
        if(first==second) ++second;
        vector<uint32_t> twice={first,second,3,3,99,99};
        auto found=singleNumberIII(twice);
        assert((found.first==first && found.second==second) ||
               (found.first==second && found.second==first));
        assert(singleAmongTriples({x,3,3,3,99,99,99})==x);
        vector<int> permutation(n);
        for(int& value:permutation) value=random()%4;
        auto expected=permutation;next_permutation(expected.begin(),expected.end());
        nextPermutation(permutation);assert(permutation==expected);
        vector<unsigned> events(3);
        for(auto& event:events) event=random()%256;
        vector<long long> intersections(8);
        for(int mask=1;mask<8;++mask) {
            unsigned common=255;
            for(int e=0;e<3;++e) if(mask>>e&1) common&=events[e];
            for(int bit=0;bit<8;++bit) intersections[mask]+=(common>>bit)&1;
        }
        unsigned combined=events[0]|events[1]|events[2];
        assert(unionCount(intersections)==popcountManual(combined));
        vector<pair<int,int>> points(n);
        for(auto& point:points) point={(int)(random()%7)-3,(int)(random()%7)-3};
        int collinear=n?1:0;bool distinct=false;
        for(int i=0;i<n;++i) for(int j=i+1;j<n;++j) if(points[i]!=points[j]) {
            distinct=true;int count=0;
            for(auto [x,y]:points)
                count+=(1LL*points[j].first-points[i].first)*(y-points[i].second)==
                       (1LL*points[j].second-points[i].second)*(x-points[i].first);
            collinear=max(collinear,count);
        }
        if(!distinct) collinear=n;
        assert(maxCollinear(points)==collinear);
        assert(manhattanDiameter(points)==bruteDiameter(points));
        long long removal=n?LLONG_MAX:0;
        for(int i=0;i<n;++i) {
            auto remaining=points;remaining.erase(remaining.begin()+i);
            removal=min(removal,bruteDiameter(remaining));
        }
        assert(minimizeManhattanAfterRemoval(points)==removal);
        array<int,4> a,b;
        for(int& x:a) x=(int)(random()%9)-4;
        for(int& x:b) x=(int)(random()%9)-4;
        if(a[0]>a[2]) swap(a[0],a[2]); if(a[1]>a[3]) swap(a[1],a[3]);
        if(b[0]>b[2]) swap(b[0],b[2]); if(b[1]>b[3]) swap(b[1],b[3]);
        assert(rectangleUnion(a,b)==bruteUnion({a,b}));
        assert(rectangleIntersection(a,b)==bruteUnion({a})+bruteUnion({b})-bruteUnion({a,b}));
    }
    assert(maxCollinear({{INT_MIN,0},{INT_MAX,0},{0,0}})==3);
    assert(manhattanDiameter({{INT_MIN,INT_MIN},{INT_MAX,INT_MAX}})==8589934590LL);

    // Enumerate the ideal interval draws used by the interview rand()% templates.
    for(int n=0;n<=5;++n) {
        map<vector<int>,int> frequencies;
        vector<int> draws;
        auto choices=[&](auto&& self,int i)->void {
            if(i==n) {
                setDraws(draws);vector<int> values(n);iota(values.begin(),values.end(),0);
                shuffleArray(values);++frequencies[values];return;
            }
            for(int draw=0;draw<n-i;++draw) {draws.push_back(draw);self(self,i+1);draws.pop_back();}
        };
        choices(choices,0);
        int expected=1;for(int i=1;i<=n;++i) expected*=i;
        assert((int)frequencies.size()==expected);
        for(auto item:frequencies) assert(item.second==1);
    }
    map<vector<int>,int> samples;
    for(int third=0;third<3;++third) for(int fourth=0;fourth<4;++fourth) {
        setDraws({third,fourth});auto sample=reservoirSample(vector<int>{0,1,2,3},2);
        sort(sample.begin(),sample.end());++samples[sample];
    }
    assert(samples.size()==6);
    for(auto item:samples) assert(item.second==2);
    assert(reservoirSample(vector<int>{},0).empty());
    assert(reservoirSample(vector<int>{1,2},2)==vector<int>({1,2}));
    array<int,10> outcomes{};
    for(int cell=0;cell<49;++cell) {
        vector<int> sequence={cell/7+1,cell%7+1,1,1};int index=0;
        int result=rand10From([&](){return sequence[index++];});
        assert(1<=result && result<=10);
        if(cell<40) {++outcomes[result-1];assert(index==2);} else assert(index==4 && result==1);
    }
    for(int count:outcomes) assert(count==4);
    array<int,5> weights{};
    for(int draw=0;draw<6;++draw) {setDraws({draw});++weights[weightedPick({0,1,2,0,3})];}
    assert((weights==array<int,5>{0,1,2,0,3}));
    map<vector<int>,int> orders;
    vector<int> draws;
    auto without=[&](auto&& self,int remaining)->void {
        if(remaining==0) {
            setDraws(draws);RandomWithoutReplacement sample(4);vector<int> order;
            for(int i=0;i<4;++i) order.push_back(*sample.pick());
            assert(!sample.pick());++orders[order];return;
        }
        for(int draw=0;draw<remaining;++draw) {draws.push_back(draw);self(self,remaining-1);draws.pop_back();}
    };
    without(without,4);assert(orders.size()==24);
    for(auto item:orders) assert(item.second==1);
    assert(!RandomWithoutReplacement(0).pick());
    set<pair<long long,long long>> lattice;
    for(int draw=0;draw<4;++draw) {
        setDraws({draw});lattice.insert(randomRectanglePoint({{0,0,1,0},{4,4,4,5}}));
    }
    assert((lattice==set<pair<long long,long long>>{{0,0},{1,0},{4,4},{4,5}}));
    for(int radiusDraw:{0,RAND_MAX/2,RAND_MAX}) for(int angleDraw:{0,RAND_MAX/2}) {
        setDraws({radiusDraw,angleDraw});auto [x,y]=randomCirclePoint(2,3,-1);
        double squared=(x-3)*(x-3)+(y+1)*(y+1);
        assert(abs(squared-4.0*radiusDraw/(RAND_MAX+1.0))<1e-10);
    }
    cout << "Math handbook runtime assertions passed" << endl;
}
"""


class MathHandbookTests(unittest.TestCase):
    def test_compiled_templates_against_oracles(self):
        compiler = shutil.which("c++")
        self.assertIsNotNone(compiler, "A C++17 compiler is required")
        snippets = re.findall(r"```cpp\n(.*?)\n```", HANDBOOK.read_text(), re.S)
        source = snippets[0] + "\n#include <cassert>\n#include <iostream>\n#include <random>\n"
        source += RANDOM_DRIVER + "\n".join(snippets[1:]) + HARNESS
        temporary_root = ROOT / ".agents"
        temporary_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="math-runtime-", dir=temporary_root) as directory:
            cpp = Path(directory) / "templates.cc"
            executable = Path(directory) / "templates"
            cpp.write_text(source)
            subprocess.run(
                [compiler, "-std=c++17", "-pedantic-errors", "-fsanitize=undefined",
                 str(cpp), "-o", str(executable)],
                check=True, capture_output=True, text=True, timeout=60,
            )
            result = subprocess.run(
                [str(executable)], check=False, capture_output=True, text=True, timeout=60,
                env=dict(os.environ, UBSAN_OPTIONS="halt_on_error=1"),
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("runtime assertions passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
