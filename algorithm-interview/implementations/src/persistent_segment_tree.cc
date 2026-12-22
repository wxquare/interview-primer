#include <algorithm>
#include <vector>

using namespace std;

class PersistentSegmentTree {
    struct Node {
        int left = 0, right = 0, sum = 0;
    };

  public:
    explicit PersistentSegmentTree(int valueCount) : n(valueCount) {
        nodes.push_back({});
        roots.push_back(0);
    }
    void append(int position) {
        roots.push_back(update(roots.back(), 0, n - 1, position));
    }
    int kth(int leftVersion, int rightVersion, int k) const {
        return kth(roots[leftVersion], roots[rightVersion], 0, n - 1, k);
    }

  private:
    int n;
    vector<Node> nodes;
    vector<int> roots;
    int clone(int index) {
        nodes.push_back(nodes[index]);
        return (int)nodes.size() - 1;
    }
    int update(int old, int left, int right, int position) {
        int now = clone(old);
        ++nodes[now].sum;
        if (left == right)
            return now;
        int mid = left + (right - left) / 2;
        if (position <= mid)
            nodes[now].left = update(nodes[old].left, left, mid, position);
        else
            nodes[now].right = update(nodes[old].right, mid + 1, right, position);
        return now;
    }
    int kth(int leftRoot, int rightRoot, int left, int right, int k) const {
        if (left == right)
            return left;
        int leftCount = nodes[nodes[rightRoot].left].sum - nodes[nodes[leftRoot].left].sum,
            mid = left + (right - left) / 2;
        if (k <= leftCount)
            return kth(nodes[leftRoot].left, nodes[rightRoot].left, left, mid, k);
        return kth(nodes[leftRoot].right, nodes[rightRoot].right, mid + 1, right, k - leftCount);
    }
};
