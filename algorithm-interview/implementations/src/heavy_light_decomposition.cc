#include <algorithm>
#include <utility>
#include <vector>

using namespace std;

class HeavyLightDecomposition {
  public:
    explicit HeavyLightDecomposition(int n)
        : graph(n), parent(n), depth(n), heavy(n, -1), head(n), pos(n), size(n) {}
    void addEdge(int u, int v) {
        graph[u].push_back(v);
        graph[v].push_back(u);
    }
    void build(int root = 0) {
        dfsSize(root, -1);
        current = 0;
        dfsDecompose(root, root);
    }
    vector<pair<int, int>> pathSegments(int u, int v) const {
        vector<pair<int, int>> result;
        while (head[u] != head[v]) {
            if (depth[head[u]] < depth[head[v]])
                swap(u, v);
            result.push_back({pos[head[u]], pos[u]});
            u = parent[head[u]];
        }
        if (depth[u] > depth[v])
            swap(u, v);
        result.push_back({pos[u], pos[v]});
        return result;
    }
    int index(int u) const {
        return pos[u];
    }

  private:
    vector<vector<int>> graph;
    vector<int> parent, depth, heavy, head, pos, size;
    int current = 0;
    int dfsSize(int u, int p) {
        parent[u] = p;
        size[u] = 1;
        int best = 0;
        for (int v : graph[u])
            if (v != p) {
                depth[v] = depth[u] + 1;
                int sub = dfsSize(v, u);
                size[u] += sub;
                if (sub > best)
                    best = sub, heavy[u] = v;
            }
        return size[u];
    }
    void dfsDecompose(int u, int h) {
        head[u] = h;
        pos[u] = current++;
        if (heavy[u] != -1)
            dfsDecompose(heavy[u], h);
        for (int v : graph[u])
            if (v != parent[u] && v != heavy[u])
                dfsDecompose(v, v);
    }
};
