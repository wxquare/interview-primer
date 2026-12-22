#include <algorithm>
#include <limits>
#include <queue>
#include <stdexcept>
#include <vector>

using namespace std;

class Dinic {
  public:
    explicit Dinic(int vertexCount)
        : graph(checkedSize(vertexCount)), level(graph.size()), nextEdge(graph.size()) {}

    void addEdge(int from, int to, long long capacity) {
        checkVertex(from);
        checkVertex(to);
        if (capacity < 0)
            throw invalid_argument("capacity must be non-negative");
        const int reverseFrom = static_cast<int>(graph[static_cast<size_t>(to)].size());
        const int reverseTo = static_cast<int>(graph[static_cast<size_t>(from)].size());
        graph[static_cast<size_t>(from)].push_back({to, reverseFrom, capacity});
        graph[static_cast<size_t>(to)].push_back({from, reverseTo, 0});
    }

    long long maxFlow(int source, int sink) {
        checkVertex(source);
        checkVertex(sink);
        if (source == sink)
            return 0;
        long long result = 0;
        while (buildLevels(source, sink)) {
            fill(nextEdge.begin(), nextEdge.end(), 0);
            while (const long long pushed = send(source, sink, numeric_limits<long long>::max())) {
                result += pushed;
            }
        }
        return result;
    }

  private:
    struct Edge {
        int to;
        int reverse;
        long long capacity;
    };
    vector<vector<Edge>> graph;
    vector<int> level;
    vector<size_t> nextEdge;

    static size_t checkedSize(int vertexCount) {
        if (vertexCount < 0)
            throw invalid_argument("vertex count must be non-negative");
        return static_cast<size_t>(vertexCount);
    }
    void checkVertex(int vertex) const {
        if (vertex < 0 || static_cast<size_t>(vertex) >= graph.size()) {
            throw out_of_range("vertex is outside the graph");
        }
    }
    bool buildLevels(int source, int sink) {
        fill(level.begin(), level.end(), -1);
        queue<int> pending;
        level[static_cast<size_t>(source)] = 0;
        pending.push(source);
        while (!pending.empty()) {
            const int current = pending.front();
            pending.pop();
            for (const Edge &edge : graph[static_cast<size_t>(current)]) {
                if (edge.capacity > 0 && level[static_cast<size_t>(edge.to)] == -1) {
                    level[static_cast<size_t>(edge.to)] = level[static_cast<size_t>(current)] + 1;
                    pending.push(edge.to);
                }
            }
        }
        return level[static_cast<size_t>(sink)] != -1;
    }
    long long send(int current, int sink, long long available) {
        if (current == sink)
            return available;
        auto &edges = graph[static_cast<size_t>(current)];
        for (size_t &index = nextEdge[static_cast<size_t>(current)]; index < edges.size();
             ++index) {
            Edge &edge = edges[index];
            if (edge.capacity == 0 ||
                level[static_cast<size_t>(edge.to)] != level[static_cast<size_t>(current)] + 1)
                continue;
            const long long pushed = send(edge.to, sink, min(available, edge.capacity));
            if (pushed == 0)
                continue;
            edge.capacity -= pushed;
            graph[static_cast<size_t>(edge.to)][static_cast<size_t>(edge.reverse)].capacity +=
                pushed;
            return pushed;
        }
        return 0;
    }
};
