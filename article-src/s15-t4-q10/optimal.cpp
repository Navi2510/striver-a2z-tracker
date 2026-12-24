class Solution {
public:
    int minimumMultiplications(vector<int>& arr, int start, int end) {
        const int MOD = 100000;
        if (start == end) return 0;

        // Step 1: numbers 0..99999 = nodes; har multiplication = 1 step → BFS
        vector<int> dist(MOD, -1);
        dist[start] = 0;
        queue<int> q;
        q.push(start);

        while (!q.empty()) {
            int x = q.front();
            q.pop();

            // Step 2: har arr value se multiply → naya node
            for (int a : arr) {
                int y = (int)((long long)x * a % MOD);
                if (dist[y] == -1) {
                    dist[y] = dist[x] + 1;
                    if (y == end) return dist[y];
                    q.push(y);
                }
            }
        }
        return -1;
    }
};
