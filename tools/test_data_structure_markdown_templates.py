"""Compile the handbook itself and compare its operations with small reference models."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
HANDBOOK = ROOT / "algorithms/02-数据结构.md"

HARNESS = r"""
struct ListFixture {
    vector<unique_ptr<ListNode>> nodes;
    ListNode* head = nullptr;
    explicit ListFixture(const vector<int>& values) {
        ListNode* tail = nullptr;
        for (int value : values) {
            nodes.push_back(make_unique<ListNode>(value));
            if (tail) tail->next = nodes.back().get();
            else head = nodes.back().get();
            tail = nodes.back().get();
        }
    }
};

vector<int> listValues(ListNode* head) {
    vector<int> answer;
    set<ListNode*> seen;
    while (head) {
        assert(seen.insert(head).second);
        answer.push_back(head->value); head=head->next;
    }
    return answer;
}

void freeTree(TreeNode* root) {
    if (!root) return;
    freeTree(root->left); freeTree(root->right); delete root;
}

vector<int> recursiveInorder(TreeNode* root) {
    if (!root) return {};
    auto result=recursiveInorder(root->left);
    result.push_back(root->value);
    auto right=recursiveInorder(root->right);
    result.insert(result.end(),right.begin(),right.end());
    return result;
}

struct CacheModel {
    struct Entry {int value; long long frequency, time;};
    int cap;
    bool lfu;
    long long time=0;
    map<int,Entry> data;
    int get(int key) {
        auto it=data.find(key);
        if(it==data.end()) return -1;
        ++it->second.frequency;it->second.time=++time;
        return it->second.value;
    }
    void put(int key,int value) {
        if(!cap) return;
        auto it=data.find(key);
        if(it!=data.end()) {it->second.value=value;get(key);return;}
        if((int)data.size()==cap) {
            auto removed=data.begin();
            for(auto current=data.begin();current!=data.end();++current) {
                auto rank=[&](const Entry& e){return make_pair(lfu?e.frequency:0LL,e.time);};
                if(rank(current->second)<rank(removed->second)) removed=current;
            }
            data.erase(removed);
        }
        data[key]={value,1,++time};
    }
};

int main() {
    srand(20261223);
    mt19937 random(20261223);
    MinStack minimum; TwoStackQueue queueModel; CircularQueue zero(0);
    assert(!minimum.pop() && !minimum.minimum() && !queueModel.pop());
    assert(!zero.push(1) && !zero.pop());
    assert(windowMaximum({},1).empty() && windowMaximum({1},0).empty());
    assert(shortestAtLeast({},0)==-1 && shortestAtLeast({-1},-2)==1);
    assert(spiralOrder({}).empty() && spiralOrder({{}}).empty());
    vector<int> empty;assert(firstMissingPositive(empty)==1);
    assert(!twoSumIndices({},0));
    assert(longestConsecutive({INT_MIN,INT_MAX})==1);
    assert(nextGreater({2,2})==vector<int>({-1,-1}));
    assert(largestRectangle({})==0 && sumSubarrayMinimums({})==0);
    assert(!kthLargest({},1) && mergeSortedArrays({{}, {}}).empty());
    DualHeap dual;assert(!dual.median());
    dual.add(INT_MIN);dual.add(INT_MAX);assert(dual.median()==-0.5);
    dual.remove(INT_MIN);dual.remove(INT_MAX);assert(!dual.median());
    assert(!reverseList(nullptr) && !cycleEntry(nullptr));
    assert(!copyRandomList(nullptr));
    assert(inorder(nullptr).empty() && levelOrder(nullptr).empty() && treeDepth(nullptr)==0);
    assert(serializeTree(nullptr)=="# ");
    assert(!deserializeTree("# ").root && validBST(nullptr));
    BSTIterator exhausted(nullptr);assert(!exhausted.next());
    WordTrie words;assert(words.startsWith("") && !words.search(""));
    words.insert("");assert(words.search(""));
    AhoCorasick noPatterns;noPatterns.build();assert(noPatterns.countMatches("abc")==0);
    assert(kmpPositions("abc","")==vector<int>({0,1,2,3}));
    DSU noNodes(0);assert(noNodes.components()==0);
    PrefixSum noPrefix({});Fenwick noBit(0);RangeAddSum noSum({});SparseTableMin noMin({});
    assert(noPrefix.query(0,-1)==0 && noBit.query(0,-1)==0);
    noSum.add(0,-1,4);assert(noSum.query(0,-1)==0 && !noMin.query(0,-1));
    bool invalid=false;
    try {noSum.query(0,0);} catch(const out_of_range&) {invalid=true;}
    assert(invalid);invalid=false;
    try {noBit.add(-1,3);} catch(const out_of_range&) {invalid=true;}
    assert(invalid);
    assert(moDistinct({},{{0,-1}})==vector<int>({0}));
    assert(distinctOffline({},{{0,-1}})==vector<long long>({0}));
    DynamicRangeMax entire(INT_MIN,INT_MAX);entire.assign(INT_MIN,INT_MAX,-7);
    entire.assign(0,0,3);assert(entire.query(INT_MIN,INT_MAX)==3);
    assert(entire.query(INT_MIN,-1)==-7 && entire.firstAtLeast(0)==0);
    IntervalCover big(INT_MIN,INT_MAX);big.add(INT_MIN,INT_MAX);
    assert(big.count()==4294967296LL);
    RandomizedSet randomSet;assert(!randomSet.getRandom());

    for(int trial=0;trial<160;++trial) {
        int n=random()%10;vector<int> nums(n);
        for(int& value:nums) value=(int)(random()%13)-6;
        auto compact=nums;vector<int> expected;
        for(int x:nums) if(x) expected.push_back(x);
        int length=expected.size();expected.resize(n,0);
        assert(compactNonzero(compact)==length && compact==expected);
        auto changed=nums;set<int> present(nums.begin(),nums.end());
        int missing=1;while(present.count(missing)) ++missing;
        assert(firstMissingPositive(changed)==missing);
        long long target=(int)(random()%15)-7,subarrays=0;
        bool pairExists=false;
        for(int l=0;l<n;++l) {
            long long sum=0;
            for(int r=l;r<n;++r) {sum+=nums[r];subarrays+=sum==target;}
            for(int r=l+1;r<n;++r) pairExists=pairExists || 1LL*nums[l]+nums[r]==target;
        }
        assert(countSubarraySum(nums,target)==subarrays);
        auto answerPair=twoSumIndices(nums,target);assert(bool(answerPair)==pairExists);
        if(answerPair) assert(answerPair->first<answerPair->second &&
                        1LL*nums[answerPair->first]+nums[answerPair->second]==target);
        int run=0,best=0;long long previous=LLONG_MIN;
        for(int x:present) {run=(1LL*x==previous+1)?run+1:1;best=max(best,run);previous=x;}
        assert(longestConsecutive(nums)==best);
        auto next=nextGreater(nums);
        long long minima=0,rectangle=0;int shortest=n+1;
        vector<int> heights(n);
        for(int i=0;i<n;++i) heights[i]=abs(nums[i]);
        for(int l=0;l<n;++l) {
            int greater=-1;
            for(int r=l+1;r<n;++r) if(nums[r]>nums[l]) {greater=r;break;}
            assert(next[l]==greater);
            int smallest=INT_MAX,height=INT_MAX;long long sum=0;
            for(int r=l;r<n;++r) {
                smallest=min(smallest,nums[r]);minima+=smallest;
                height=min(height,heights[r]);rectangle=max(rectangle,1LL*height*(r-l+1));
                sum+=nums[r];if(sum>=target) shortest=min(shortest,r-l+1);
            }
        }
        assert(sumSubarrayMinimums(nums)==minima && largestRectangle(heights)==rectangle);
        assert(shortestAtLeast(nums,target)==(shortest==n+1?-1:shortest));
        for(int k=1;k<=n;++k) {
            vector<int> windows;
            for(int l=0;l+k<=n;++l) windows.push_back(*max_element(nums.begin()+l,nums.begin()+l+k));
            assert(windowMaximum(nums,k)==windows);
            auto sorted=nums;sort(sorted.rbegin(),sorted.rend());
            assert(kthLargest(nums,k)==sorted[k-1]);
        }
        vector<vector<int>> arrays(3);
        for(int i=0;i<n;++i) arrays[i%3].push_back(nums[i]);
        for(auto& row:arrays) sort(row.begin(),row.end());
        auto sorted=nums;sort(sorted.begin(),sorted.end());
        assert(mergeSortedArrays(arrays)==sorted);

        ListFixture fixture(nums);vector<ListNode*> identities;
        for(auto node=fixture.head;node;node=node->next) identities.push_back(node);
        fixture.head=reverseList(fixture.head);auto backwards=nums;reverse(backwards.begin(),backwards.end());
        assert(listValues(fixture.head)==backwards);
        fixture.head=reverseList(fixture.head);assert(listValues(fixture.head)==nums);
        auto node=fixture.head;for(auto identity:identities) {assert(node==identity);node=node->next;}
        if(n) {
            int left=1+random()%n,right=left+random()%(n-left+1);
            auto expected=nums;reverse(expected.begin()+left-1,expected.begin()+right);
            fixture.head=reverseRange(fixture.head,left,right);assert(listValues(fixture.head)==expected);
            fixture.head=reverseRange(fixture.head,left,right);assert(listValues(fixture.head)==nums);
            int entry=random()%n;fixture.nodes.back()->next=fixture.nodes[entry].get();
            assert(cycleEntry(fixture.head)==fixture.nodes[entry].get());
            fixture.nodes.back()->next=nullptr;
        }
        assert(!cycleEntry(fixture.head));

        auto beforePalindrome=nums, reversedValues=nums;
        reverse(reversedValues.begin(),reversedValues.end());
        assert(palindromeList(fixture.head)==(nums==reversedValues));
        assert(listValues(fixture.head)==beforePalindrome);
        auto identity=fixture.head;
        for(auto original:identities) {assert(identity==original);identity=identity->next;}
        int group=1+random()%5;
        auto grouped=nums;
        for(int begin=0;begin+group<=n;begin+=group)
            reverse(grouped.begin()+begin,grouped.begin()+begin+group);
        fixture.head=reverseGroups(fixture.head,group);assert(listValues(fixture.head)==grouped);
        fixture.head=reverseGroups(fixture.head,group);assert(listValues(fixture.head)==nums);
        fixture.head=sortList(fixture.head);assert(listValues(fixture.head)==sorted);

        vector<int> a,b;for(int i=0;i<n;++i) (i%2?a:b).push_back(nums[i]);
        sort(a.begin(),a.end());sort(b.begin(),b.end());
        ListFixture first(a),second(b);
        assert(listValues(mergeLists(first.head,second.head))==sorted);

        vector<unique_ptr<RandomNode>> originals;
        for(int x:nums) originals.push_back(make_unique<RandomNode>(x));
        for(int i=0;i<n;++i) {
            originals[i]->next=i+1<n?originals[i+1].get():nullptr;
            int index=random()%(n+1);
            originals[i]->random=index<n?originals[index].get():nullptr;
        }
        RandomNode* copied=copyRandomList(n?originals[0].get():nullptr);
        vector<unique_ptr<RandomNode>> copies;
        for(auto node=copied;node;node=node->next) copies.emplace_back(node);
        assert(copies.size()==originals.size());
        for(int i=0;i<n;++i) {
            assert(copies[i].get()!=originals[i].get() && copies[i]->value==originals[i]->value);
            int index=-1;
            for(int j=0;j<n;++j) if(originals[j].get()==originals[i]->random) index=j;
            assert(copies[i]->random==(index<0?nullptr:copies[index].get()));
        }

        OwnedTree tree;
        for(int x:nums) tree.nodes.push_back(make_unique<TreeNode>(x));
        if(n) tree.root=tree.nodes[0].get();
        for(int i=1;i<n;++i) {
            int parent=(i-1)/2;
            if(i%2) tree.nodes[parent]->left=tree.nodes[i].get();
            else tree.nodes[parent]->right=tree.nodes[i].get();
        }
        assert(inorder(tree.root)==recursiveInorder(tree.root));
        auto encoding=serializeTree(tree.root);auto restored=deserializeTree(encoding);
        assert(serializeTree(restored.root)==encoding && inorder(restored.root)==inorder(tree.root));
        vector<int> flattened;
        for(auto& level:levelOrder(tree.root)) flattened.insert(flattened.end(),level.begin(),level.end());
        assert(flattened==nums);
        int depth=0;for(int nodes=n;nodes;nodes/=2) ++depth;
        assert(treeDepth(tree.root)==depth);
        TreeNode* bst=nullptr;set<int> reference;
        for(int x:nums) {insertBST(bst,x);reference.insert(x);}
        assert(validBST(bst) && inorder(bst)==vector<int>(reference.begin(),reference.end()));

        vector<int> preorder;
        auto visit=[&](auto&& self,TreeNode* node)->void {
            if(!node) return;
            preorder.push_back(node->value);
            self(self,node->left);self(self,node->right);
        };
        visit(visit,bst);
        auto reconstruction=buildFromPreorder(preorder,inorder(bst));
        assert(serializeTree(reconstruction.root)==serializeTree(bst));

        BSTIterator iterator(bst);vector<int> seen;
        while(auto value=iterator.next()) seen.push_back(*value);
        assert(seen==inorder(bst));
        for(int x:nums) {
            bst=eraseBST(bst,x);reference.erase(x);
            assert(validBST(bst) && inorder(bst)==vector<int>(reference.begin(),reference.end()));
        }
        freeTree(bst);
        int k=random()%6;long long tolerance=(int)(random()%8)-1;bool close=false;
        for(int i=0;i<n;++i) for(int j=0;j<i;++j)
            close=close || (i-j<=k && llabs(1LL*nums[i]-nums[j])<=tolerance);
        assert(nearbyAlmostDuplicate(nums,k,tolerance)==close);

        string text,pattern;for(int i=0;i<n;++i) text+='a'+random()%3;
        for(unsigned i=0;i<random()%6;++i) pattern+='a'+random()%3;
        vector<int> positions;
        for(int i=0;i+(int)pattern.size()<=(int)text.size();++i)
            if(text.compare(i,pattern.size(),pattern)==0) positions.push_back(i);
        assert(kmpPositions(text,pattern)==positions);
        auto prefix=prefixFunction(pattern);
        for(int end=0;end<(int)pattern.size();++end) {
            int length=0;
            for(int len=1;len<=end;++len)
                if(pattern.substr(0,len)==pattern.substr(end-len+1,len)) length=len;
            assert(prefix[end]==length);
        }
        WordTrie trie;set<string> dictionary;AhoCorasick automaton;vector<string> patterns;
        for(int j=0;j<6;++j) {
            string word;int length=random()%5;
            for(int l=0;l<length;++l) word+='a'+random()%3;
            trie.insert(word);dictionary.insert(word);
            if(!word.empty()) {patterns.push_back(word);automaton.insert(word);}
        }
        automaton.build();long long matches=0;
        for(const auto& word:patterns) for(int i=0;i+(int)word.size()<=(int)text.size();++i)
            matches+=text.compare(i,word.size(),word)==0;
        assert(automaton.countMatches(text)==matches);
        for(int j=0;j<10;++j) {
            string query;int length=random()%5;
            for(int l=0;l<length;++l) query+="abc."[random()%4];
            bool exists=false;
            for(auto word:dictionary) if(word.size()==query.size()) {
                bool same=true;
                for(int i=0;i<(int)word.size();++i) if(query[i]!='.' && query[i]!=word[i]) same=false;
                exists=exists||same;
            }
            assert(trie.search(query)==exists);
        }
        for(const auto& word:dictionary) {
            assert(trie.search(word));
            for(int len=0;len<=(int)word.size();++len) assert(trie.startsWith(word.substr(0,len)));
        }

        PrefixSum prefixSum(nums);Fenwick fenwick(n);RangeAddSum sumTree(nums);SparseTableMin sparse(nums);
        for(int i=0;i<n;++i) fenwick.add(i,nums[i]);
        vector<long long> plain(nums.begin(),nums.end());
        auto ranks=compress(nums);auto fingerprint=parityFingerprint(nums);
        for(int i=0;i<n;++i) for(int j=0;j<n;++j)
            assert((nums[i]<nums[j])==(ranks[i]<ranks[j]) &&
                   (nums[i]==nums[j])==(ranks[i]==ranks[j]));
        vector<pair<int,int>> queries={{0,-1}};
        vector<int> distinct;vector<long long> distinctLong;
        distinct.push_back(0);distinctLong.push_back(0);
        for(int l=0;l<n;++l) for(int r=l;r<n;++r) {
            long long sum=accumulate(nums.begin()+l,nums.begin()+r+1,0LL);
            assert(prefixSum.query(l,r)==sum && fenwick.query(l,r)==sum && sumTree.query(l,r)==sum);
            assert(sparse.query(l,r)==*min_element(nums.begin()+l,nums.begin()+r+1));
            queries.push_back({l,r});set<int> unique(nums.begin()+l,nums.begin()+r+1);
            distinct.push_back(unique.size());distinctLong.push_back(unique.size());
            map<int,int> count;for(int i=l;i<=r;++i) ++count[nums[i]];
            bool even=true;for(auto item:count) if(item.second%2) even=false;
            if(even) assert(rangeXor(fingerprint,l,r)==0);
        }
        assert(moDistinct(nums,queries)==distinct && distinctOffline(nums,queries)==distinctLong);
        vector<array<int,3>> operations;vector<long long> difference(n);
        for(int step=0;n && step<30;++step) {
            int l=random()%n,r=random()%n;if(l>r) swap(l,r);
            int delta=(int)(random()%11)-5;
            if(random()%2) {
                sumTree.add(l,r,delta);operations.push_back({l,r,delta});
                for(int i=l;i<=r;++i) {plain[i]+=delta;difference[i]+=delta;}
            } else assert(sumTree.query(l,r)==accumulate(plain.begin()+l,plain.begin()+r+1,0LL));
        }
        assert(rangeAdd(n,operations)==difference);
        if(n) {
            DynamicRangeMax maximum(0,n-1);IntervalCover coverage(0,n-1);
            vector<int> values(n);vector<bool> covered(n);
            for(int step=0;step<60;++step) {
                int l=random()%n,r=random()%n;if(l>r) swap(l,r);
                int value=(int)(random()%21)-10;
                if(random()%2) {maximum.assign(l,r,value);fill(values.begin()+l,values.begin()+r+1,value);}
                assert(maximum.query(l,r)==*max_element(values.begin()+l,values.begin()+r+1));
                coverage.add(l,r);fill(covered.begin()+l,covered.begin()+r+1,true);
                assert(coverage.count()==count(covered.begin(),covered.end(),true));
                optional<int> first;
                for(int i=0;i<n;++i) if(values[i]>=value) {first=i;break;}
                assert(maximum.firstAtLeast(value)==first);
            }
        }
        DSU dsu(n);vector<int> label(n);iota(label.begin(),label.end(),0);
        for(int step=0;n && step<30;++step) {
            int a=random()%n,b=random()%n,old=label[b],replacement=label[a];
            assert(dsu.unite(a,b)==(old!=replacement));
            for(int& x:label) if(x==old) x=replacement;
            assert(dsu.components()==(int)set<int>(label.begin(),label.end()).size());
            for(int i=0;i<n;++i) for(int j=0;j<n;++j)
                assert((dsu.find(i)==dsu.find(j))==(label[i]==label[j]));
        }
    }

    for(int capacity=0;capacity<5;++capacity) {
        LRUCache lru(capacity);LFUCache lfu(capacity);
        CacheModel recent{capacity,false},frequent{capacity,true};
        CircularQueue circular(capacity);deque<int> reference;
        for(int step=0;step<500;++step) {
            int key=random()%8,value=random()%100;
            if(random()%2) {lru.put(key,value);lfu.put(key,value);recent.put(key,value);frequent.put(key,value);}
            else {assert(lru.get(key)==recent.get(key));assert(lfu.get(key)==frequent.get(key));}
            if(random()%2) {
                bool allowed=(int)reference.size()<capacity;
                assert(circular.push(value)==allowed);if(allowed) reference.push_back(value);
            } else {
                optional<int> next;
                if(!reference.empty()) {next=reference.front();reference.pop_front();}
                assert(circular.pop()==next);
            }
        }
    }
    vector<int> stackReference;deque<int> queueReference;multiset<int> medianReference,skipReference;
    MinStack minStack;TwoStackQueue fifo;DualHeap medianHeap;SkipList skip;RandomizedSet randomized;
    set<int> randomReference;
    for(int step=0;step<2000;++step) {
        int value=(int)(random()%17)-8;
        if(random()%2 || stackReference.empty()) {minStack.push(value);stackReference.push_back(value);}
        else {assert(minStack.pop()==stackReference.back());stackReference.pop_back();}
        assert(minStack.minimum()==(stackReference.empty()?nullopt:optional<int>(*min_element(stackReference.begin(),stackReference.end()))));
        if(random()%2) {fifo.push(value);queueReference.push_back(value);}
        else {optional<int> expected;if(!queueReference.empty()){expected=queueReference.front();queueReference.pop_front();}assert(fifo.pop()==expected);}
        if(random()%2 || medianReference.empty()) {medianHeap.add(value);medianReference.insert(value);}
        else {auto it=medianReference.begin();advance(it,random()%medianReference.size());medianHeap.remove(*it);medianReference.erase(it);}
        optional<double> expected;
        if(!medianReference.empty()) {
            auto upper=medianReference.begin();advance(upper,medianReference.size()/2);
            expected=medianReference.size()%2?*upper:(1LL*(*prev(upper))+*upper)/2.0;
        }
        assert(medianHeap.median()==expected);
        if(random()%2) {skip.add(value);skipReference.insert(value);assert(randomized.insert(value)==randomReference.insert(value).second);}
        else {
            auto it=skipReference.find(value);bool exists=it!=skipReference.end();
            assert(skip.erase(value)==exists);if(exists) skipReference.erase(it);
            assert(randomized.remove(value)==(randomReference.erase(value)!=0));
        }
        for(int key=-9;key<=9;++key) assert(skip.search(key)==(skipReference.count(key)!=0));
        auto picked=randomized.getRandom();assert(bool(picked)==!randomReference.empty());
        if(picked) assert(randomReference.count(*picked));
    }

    for(int mask=0;mask<512;++mask) {
        vector<vector<int>> board(3,vector<int>(3));
        for(int i=0;i<9;++i) board[i/3][i%3]=mask>>i&1;
        auto expected=board;
        for(int r=0;r<3;++r) for(int c=0;c<3;++c) {
            int alive=0;
            for(int u=0;u<3;++u) for(int v=0;v<3;++v)
                if((r!=u || c!=v) && abs(r-u)<=1 && abs(c-v)<=1) alive+=board[u][v];
            expected[r][c]=alive==3 || (board[r][c] && alive==2);
        }
        gameOfLife(board);assert(board==expected);
    }
    for(int rows=0;rows<=4;++rows) for(int columns=0;columns<=4;++columns) {
        vector<vector<int>> board(rows,vector<int>(columns));
        int next=0;for(auto& row:board) for(int& value:row) value=next++;
        vector<int> expected;
        if(rows && columns) {
            vector<vector<bool>> visited(rows,vector<bool>(columns));
            array<pair<int,int>,4> dirs={{{0,1},{1,0},{0,-1},{-1,0}}};
            int r=0,c=0,direction=0;
            for(int step=0;step<rows*columns;++step) {
                expected.push_back(board[r][c]);visited[r][c]=true;
                int nr=r+dirs[direction].first,nc=c+dirs[direction].second;
                if(nr<0 || nr>=rows || nc<0 || nc>=columns || visited[nr][nc]) {
                    direction=(direction+1)%4;
                    nr=r+dirs[direction].first;nc=c+dirs[direction].second;
                }
                r=nr;c=nc;
            }
        }
        assert(spiralOrder(board)==expected);
        if(rows==columns) {
            auto rotated=board;rotateSquare(rotated);
            for(int r=0;r<rows;++r) for(int c=0;c<columns;++c)
                assert(rotated[c][rows-1-r]==board[r][c]);
        }
    }

    TreeNode* extreme=nullptr;insertBST(extreme,INT_MIN);insertBST(extreme,INT_MAX);
    assert(validBST(extreme));freeTree(extreme);
    assert(nearbyAlmostDuplicate({INT_MIN,INT_MAX},1,4294967295LL));
    assert(!nearbyAlmostDuplicate({INT_MIN,INT_MAX},1,4294967294LL));

    // Migrated handwritten containers are checked against standard-container models.
    HashMap chained(1); ArrayMap probed(1); map<int,int> reference;
    for (int step = 0; step < 1000; ++step) {
        int key = (step * 37) % 101 - 50;
        if (step % 3 == 0) {
            bool expected = reference.erase(key) != 0;
            assert(chained.erase(key) == expected && probed.erase(key) == expected);
        } else {
            reference[key] = step;
            chained.put(key, step); probed.put(key, step);
        }
        assert(chained.size() == reference.size() && probed.size() == reference.size());
        for (int candidate = -50; candidate <= 50; ++candidate) {
            auto it = reference.find(candidate);
            optional<int> expected = it == reference.end() ? nullopt : optional<int>(it->second);
            assert(chained.get(candidate) == expected && probed.get(candidate) == expected);
        }
    }
    ArrayStack arrayStack; QueueStack queueStack;
    for (int i = 0; i < 100; ++i) { arrayStack.push(i); queueStack.push(i); }
    for (int i = 99; i >= 0; --i) {
        assert(arrayStack.top() == i && arrayStack.pop() == i);
        assert(queueStack.top() == i && queueStack.pop() == i);
    }
    bool threw = false;
    try { arrayStack.pop(); } catch (const out_of_range&) { threw = true; }
    assert(threw);
    TwoStackQueue queue;
    assert(queue.empty() && !queue.front()); queue.push(1); queue.push(2);
    assert(queue.front() == 1 && queue.pop() == 1); queue.push(3);
    assert(queue.pop() == 2 && queue.pop() == 3 && !queue.pop());
    LinkedList owned;
    owned.pushBack(1); owned.pushBack(2); owned.pushFront(0);
    assert(owned.eraseFirst(2)); owned.pushBack(3); owned.reverse();
    ostringstream printed; auto* previous = cout.rdbuf(printed.rdbuf()); owned.print();
    cout.rdbuf(previous); assert(printed.str() == "3 1 0 \n");
    assert(owned.eraseFirst(3) && owned.eraseFirst(0) && owned.eraseFirst(1));
    assert(owned.size() == 0 && !owned.eraseFirst(1)); owned.pushBack(5); owned.clear();
    BinarySearchTree bst;
    for (int value : {5,3,7,2,4,6,8}) assert(bst.insert(value));
    assert(!bst.insert(5));
    for (int value : {5,2,7,3,4,6,8}) { assert(bst.search(value)); assert(bst.erase(value)); }
    assert(!bst.search(5) && !bst.erase(5));
    WordTrie checked;
    checked.insert(""); checked.insert("apple");
    assert(checked.search("") && checked.search("a..le") && checked.startsWith("app"));
    threw = false;
    try { checked.insert("Bad"); } catch (const invalid_argument&) { threw = true; }
    assert(threw && !checked.search("bad"));
    long long now = 100;
    LRUCacheTTL timed(2, [&] { return now; });
    timed.put(1,10,100); timed.put(2,20,1); assert(timed.get(2) == 20);
    now = 101; timed.put(3,30,5);
    assert(timed.get(1) == 10 && timed.get(2) == -1 && timed.get(3) == 30);
    now = 102; timed.put(3,31,10); now = 106; assert(timed.get(3) == 31);
    now = 112; assert(timed.get(3) == -1);
    GenericLRUCacheTTL<string,string> generic(1, [&] { return now; });
    generic.put("key","value",1); assert(generic.get("key") == "value");
    now = 113; assert(!generic.get("key"));
    threw = false;
    try { generic.put("key","value",0); } catch (const invalid_argument&) { threw = true; }
    assert(threw);
    ThreadSafeLRU shared(64);
    ThreadSafeLRUCacheTTL<int,int> sharedTTL(64, [] { return 0LL; });
    vector<thread> workers;
    for (int worker = 0; worker < 4; ++worker)
        workers.emplace_back([&,worker] {
            for (int i = 0; i < 16; ++i) {
                int key = worker * 16 + i;
                shared.put(key,key); sharedTTL.put(key,key,10);
                assert(shared.get(key) == key && sharedTTL.get(key) == key);
            }
        });
    for (auto& worker : workers) worker.join();
    for (int key = 0; key < 64; ++key)
        assert(shared.get(key) == key && sharedTTL.get(key) == key);

    cout << "Data structure handbook runtime assertions passed" << endl;
}
"""


class DataStructureHandbookTests(unittest.TestCase):
    def test_compiled_templates_against_oracles(self):
        compiler = shutil.which("c++")
        self.assertIsNotNone(compiler, "A C++17 compiler is required")
        snippets = re.findall(r"```cpp\n(.*?)\n```", HANDBOOK.read_text(), re.S)
        source = "#include <cassert>\n#include <climits>\n#include <iostream>\n#include <random>\n#include <thread>\n"
        source += "\n".join(snippets) + HARNESS
        temporary_root = ROOT / ".agents"
        temporary_root.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(prefix="data-structures-runtime-", dir=temporary_root) as directory:
            cpp = Path(directory) / "templates.cc"
            executable = Path(directory) / "templates"
            cpp.write_text(source)
            compiled = subprocess.run(
                [compiler, "-std=c++17", "-pthread", "-pedantic-errors", "-fsanitize=undefined",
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
