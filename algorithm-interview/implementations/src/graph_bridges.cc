#include <algorithm>
#include <vector>

using namespace std;

class BridgeAndCutVertex {
  public:
    explicit BridgeAndCutVertex(int n) : graph(n), tin(n, -1), low(n), isCut(n, false) {}
    void addEdge(int u, int v) {
        int id = edges++;
        graph[u].push_back({v, id});
        graph[v].push_back({u, id});
    }
    void build() {
        for (int i = 0; i < (int)graph.size(); ++i)
            if (tin[i] == -1)
                dfs(i, -1);
    }
    const vector<pair<int, int>> &bridges() const {
        return bridgeEdges;
    }
    const vector<bool> &cutVertices() const {
        return isCut;
    }

  private:
    vector<vector<pair<int, int>>> graph;
    vector<int> tin, low;
    vector<bool> isCut;
    vector<pair<int, int>> bridgeEdges;
    int timer = 0, edges = 0;
    void dfs(int u, int parentEdge) {
        tin[u] = low[u] = timer++;
        int children = 0;
        for (auto [v, id] : graph[u]) {
            if (id == parentEdge)
                continue;
            if (tin[v] != -1)
                low[u] = min(low[u], tin[v]);
            else {
                dfs(v, id);
                low[u] = min(low[u], low[v]);
                ++children;
                if (low[v] > tin[u])
                    bridgeEdges.push_back({u, v});
                if (parentEdge != -1 && low[v] >= tin[u])
                    isCut[u] = true;
            }
        }
        if (parentEdge == -1 && children > 1)
            isCut[u] = true;
    }
};
