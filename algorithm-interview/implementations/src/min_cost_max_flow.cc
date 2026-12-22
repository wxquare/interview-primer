#include <algorithm>
#include <limits>
#include <queue>
#include <utility>
#include <vector>

using namespace std;

class MinCostMaxFlow {
    struct Edge {
        int to, rev, capacity, cost;
    };

  public:
    explicit MinCostMaxFlow(int n) : graph(n) {}
    void addEdge(int from, int to, int capacity, int cost) {
        graph[from].push_back({to, (int)graph[to].size(), capacity, cost});
        graph[to].push_back({from, (int)graph[from].size() - 1, 0, -cost});
    }
    pair<int, long long> flow(int source, int sink, int limit = numeric_limits<int>::max()) {
        const int inf = numeric_limits<int>::max() / 4;
        int totalFlow = 0;
        long long totalCost = 0;
        while (totalFlow < limit) {
            vector<int> dist(graph.size(), inf), parentV(graph.size()), parentE(graph.size());
            vector<bool> inQueue(graph.size());
            queue<int> q;
            dist[source] = 0;
            q.push(source);
            inQueue[source] = true;
            while (!q.empty()) {
                int u = q.front();
                q.pop();
                inQueue[u] = false;
                for (int i = 0; i < (int)graph[u].size(); ++i) {
                    const Edge &e = graph[u][i];
                    if (e.capacity > 0 && dist[e.to] > dist[u] + e.cost) {
                        dist[e.to] = dist[u] + e.cost;
                        parentV[e.to] = u;
                        parentE[e.to] = i;
                        if (!inQueue[e.to])
                            q.push(e.to), inQueue[e.to] = true;
                    }
                }
            }
            if (dist[sink] == inf)
                break;
            int add = limit - totalFlow;
            for (int v = sink; v != source; v = parentV[v])
                add = min(add, graph[parentV[v]][parentE[v]].capacity);
            for (int v = sink; v != source; v = parentV[v]) {
                Edge &e = graph[parentV[v]][parentE[v]];
                e.capacity -= add;
                graph[v][e.rev].capacity += add;
            }
            totalFlow += add;
            totalCost += 1LL * add * dist[sink];
        }
        return {totalFlow, totalCost};
    }

  private:
    vector<vector<Edge>> graph;
};
