class Solution {
public:
    vector<int> shortestPath(int N, int M, vector<vector<int>>& edges) {
        const int INF = INT_MAX;
        vector<int> dist(N, INF);
        dist[0] = 0;

        // Step 1: saare edges N − 1 baar relax (Bellman-Ford) — kisi bhi order me chalta
        for (int round = 0; round < N - 1; round++) {
            for (auto& e : edges) {
                if (dist[e[0]] != INF && dist[e[0]] + e[2] < dist[e[1]]) dist[e[1]] = dist[e[0]] + e[2];
            }
        }

        // Step 2: nahi pahunche → −1
        for (int i = 0; i < N; i++)
            if (dist[i] == INF) dist[i] = -1;
        return dist;
    }
};
