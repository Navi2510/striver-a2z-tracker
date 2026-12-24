class Solution {
public:
    int findCheapestPrice(int n, vector<vector<int>>& flights, int src, int dst, int k) {
        // Step 1: Bellman-Ford sirf k + 1 rounds (max k + 1 flights)
        vector<int> dist(n, INT_MAX);
        dist[src] = 0;
        for (int round = 0; round <= k; round++) {
            // Step 2: pichhle round ki copy se relax → ek round me ek hi flight badhe
            vector<int> prev = dist;
            for (auto& f : flights) {
                if (prev[f[0]] != INT_MAX && prev[f[0]] + f[2] < dist[f[1]]) dist[f[1]] = prev[f[0]] + f[2];
            }
        }
        return dist[dst] == INT_MAX ? -1 : dist[dst];
    }
};
