#include <cassert>
#include <string>
#include <tuple>
#include <vector>

#include "coordinate_compression.cc"
#include "data_structure_union_find_template.cc"
#include "fast_io_debug.hpp"
#include "graph_bridges.cc"
#include "graph_zero_one_bfs.cc"
#include "heavy_light_decomposition.cc"
#include "linear_basis.cc"
#include "manacher.cc"
#include "matrix_exponentiation.cc"
#include "min_cost_max_flow.cc"
#include "monotonic_structures.cc"
#include "persistent_segment_tree.cc"
#include "sparse_table.cc"
#include "tree_rerooting_dp.cc"
#include "z_function.cc"

using namespace std;

int main() {
    UnionFind uf(3);
    assert(uf.unite(0, 1) && uf.connected(0, 1) && uf.count() == 2);
    BridgeAndCutVertex bridge(3);
    bridge.addEdge(0, 1);
    bridge.addEdge(1, 2);
    bridge.build();
    assert(bridge.bridges().size() == 2);
    assert(zeroOneBfs(3, {{0, 1, 0}, {1, 2, 1}}, 0)[2] == 1);
    HeavyLightDecomposition hld(3);
    hld.addEdge(0, 1);
    hld.addEdge(1, 2);
    hld.build();
    assert(!hld.pathSegments(0, 2).empty());
    vector<vector<int>> tree{{1}, {0, 2}, {1}};
    assert(sumOfDistancesInTree(3, tree) == vector<long long>({3, 2, 3}));
    assert(SparseTableMin({3, 1, 2}).query(0, 2) == 1);
    assert(nextGreaterIndex({2, 1, 3}) == vector<int>({2, 2, -1}));
    assert(slidingWindowMaximum({1, 3, 2}, 2) == vector<int>({3, 3}));
    assert(longestPalindromicSubstring("babad").size() == 3);
    assert(zFunction("aaaa") == vector<int>({4, 3, 2, 1}));
    MinCostMaxFlow flow(2);
    flow.addEdge(0, 1, 2, 3);
    auto flowResult = flow.flow(0, 1);
    assert(flowResult.first == 2 && flowResult.second == 6);
    PersistentSegmentTree pst(5);
    pst.append(2);
    pst.append(1);
    assert(pst.kth(0, 2, 1) == 1);
    LinearBasis basis;
    basis.insert(3);
    basis.insert(5);
    assert(basis.maxXor() == 6 && basis.representable(6));
    Matrix fibonacci{{1, 1}, {1, 0}};
    assert(matrixPower(fibonacci, 5, 1000000007LL)[0][1] == 5);
    CoordinateCompression<int> compression({30, 10, 30, 20});
    assert(compression.size() == 3 && compression.index(20) == 1);
    fastIo();
    debug(0);
}
