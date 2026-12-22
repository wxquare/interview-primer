#include <cstddef>
#include <queue>
#include <stdexcept>
#include <utility>
#include <vector>

using namespace std;

class LowestCommonAncestor {
  public:
    LowestCommonAncestor(int vertexCount, const vector<pair<int, int>> &edges, int root = 0)
        : size(checkedSize(vertexCount)), depth(size, -1) {
        checkVertex(root);
        vector<vector<int>> graph(size);
        for (const auto &[first, second] : edges) {
            checkVertex(first);
            checkVertex(second);
            graph[static_cast<size_t>(first)].push_back(second);
            graph[static_cast<size_t>(second)].push_back(first);
        }
        size_t levels = 1;
        while ((size_t{1} << levels) <= size)
            ++levels;
        parent.assign(levels, vector<int>(size, root));
        queue<int> pending;
        depth[static_cast<size_t>(root)] = 0;
        pending.push(root);
        while (!pending.empty()) {
            const int current = pending.front();
            pending.pop();
            for (int next : graph[static_cast<size_t>(current)]) {
                if (depth[static_cast<size_t>(next)] != -1)
                    continue;
                depth[static_cast<size_t>(next)] = depth[static_cast<size_t>(current)] + 1;
                parent[0][static_cast<size_t>(next)] = current;
                pending.push(next);
            }
        }
        for (int value : depth) {
            if (value == -1)
                throw invalid_argument("graph must be connected");
        }
        for (size_t level = 1; level < parent.size(); ++level) {
            for (size_t vertex = 0; vertex < size; ++vertex) {
                parent[level][vertex] =
                    parent[level - 1][static_cast<size_t>(parent[level - 1][vertex])];
            }
        }
    }

    int query(int first, int second) const {
        checkVertex(first);
        checkVertex(second);
        if (depth[static_cast<size_t>(first)] < depth[static_cast<size_t>(second)])
            swap(first, second);
        int difference = depth[static_cast<size_t>(first)] - depth[static_cast<size_t>(second)];
        for (size_t level = 0; difference > 0; ++level, difference >>= 1) {
            if ((difference & 1) != 0)
                first = parent[level][static_cast<size_t>(first)];
        }
        if (first == second)
            return first;
        for (size_t level = parent.size(); level-- > 0;) {
            if (parent[level][static_cast<size_t>(first)] !=
                parent[level][static_cast<size_t>(second)]) {
                first = parent[level][static_cast<size_t>(first)];
                second = parent[level][static_cast<size_t>(second)];
            }
        }
        return parent[0][static_cast<size_t>(first)];
    }

  private:
    size_t size;
    vector<int> depth;
    vector<vector<int>> parent;
    static size_t checkedSize(int vertexCount) {
        if (vertexCount <= 0)
            throw invalid_argument("vertex count must be positive");
        return static_cast<size_t>(vertexCount);
    }
    void checkVertex(int vertex) const {
        if (vertex < 0 || static_cast<size_t>(vertex) >= size)
            throw out_of_range("vertex is outside the tree");
    }
};
