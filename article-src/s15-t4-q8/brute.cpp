class Solution {
public:
    int networkDelayTime(vector<vector<int>>& times, int n, int k) {
        // Step 1: Bellman-Ford, nodes 1..n
        vector<int> dist(n + 1, INT_MAX);
        dist[k] = 0;
        for (int round = 1; round < n; round++)
            for (auto& t : times)
                if (dist[t[0]] != INT_MAX && dist[t[0]] + t[2] < dist[t[1]]) dist[t[1]] = dist[t[0]] + t[2];

        // Step 2: sabse der se pahunchne wala; koi nahi pahuncha → −1
        int ans = 0;
        for (int i = 1; i <= n; i++) {
            if (dist[i] == INT_MAX) return -1;
            ans = max(ans, dist[i]);
        }
        return ans;
    }
};
