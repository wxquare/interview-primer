#include <algorithm>
#include <limits>
#include <queue>
#include <stdexcept>
#include <utility>
#include <vector>

using namespace std;

namespace graphCycles {
int shortestUndirectedCycle(int vertexCount, const vector<pair<int, int>> &edges) {
    if (vertexCount < 0)
        throw invalid_argument("vertex count must be non-negative");
    vector<vector<int>> graph(static_cast<size_t>(vertexCount));
    for (const auto &[from, to] : edges) {
        if (from < 0 || from >= vertexCount || to < 0 || to >= vertexCount) {
            throw out_of_range("edge endpoint is outside the graph");
        }
        graph[static_cast<size_t>(from)].push_back(to);
        graph[static_cast<size_t>(to)].push_back(from);
    }
    int answer = numeric_limits<int>::max();
    for (int start = 0; start < vertexCount; ++start) {
        vector<int> distance(static_cast<size_t>(vertexCount), -1);
        vector<int> parent(static_cast<size_t>(vertexCount), -1);
        queue<int> pending;
        distance[static_cast<size_t>(start)] = 0;
        pending.push(start);
        while (!pending.empty()) {
            const int current = pending.front();
            pending.pop();
            for (int next : graph[static_cast<size_t>(current)]) {
                if (distance[static_cast<size_t>(next)] == -1) {
                    distance[static_cast<size_t>(next)] =
                        distance[static_cast<size_t>(current)] + 1;
                    parent[static_cast<size_t>(next)] = current;
                    pending.push(next);
                } else if (parent[static_cast<size_t>(current)] != next) {
                    answer = min(answer, distance[static_cast<size_t>(current)] +
                                             distance[static_cast<size_t>(next)] + 1);
                }
            }
        }
    }
    return answer == numeric_limits<int>::max() ? -1 : answer;
}

int longestDirectedCycle(const vector<int> &next) {
    const int size = static_cast<int>(next.size());
    for (int vertex : next) {
        if (vertex < -1 || vertex >= size)
            throw out_of_range("successor is outside the graph");
    }
    vector<int> visit(static_cast<size_t>(size), 0);
    vector<int> depth(static_cast<size_t>(size), 0);
    int answer = -1;
    for (int start = 0; start < size; ++start) {
        if (visit[static_cast<size_t>(start)] != 0)
            continue;
        const int marker = start + 1;
        int current = start, currentDepth = 0;
        while (current != -1 && visit[static_cast<size_t>(current)] == 0) {
            visit[static_cast<size_t>(current)] = marker;
            depth[static_cast<size_t>(current)] = currentDepth++;
            current = next[static_cast<size_t>(current)];
        }
        if (current != -1 && visit[static_cast<size_t>(current)] == marker) {
            answer = max(answer, currentDepth - depth[static_cast<size_t>(current)]);
        }
    }
    return answer;
}
} // namespace graphCycles
