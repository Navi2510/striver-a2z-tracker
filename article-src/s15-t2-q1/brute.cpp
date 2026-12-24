class Solution {
public:
    int findCircleNum(vector<vector<int>>& isConnected) {
        int n = isConnected.size(), count = 0;
        vector<bool> vis(n, false);

        for (int i = 0; i < n; i++) {
            if (vis[i]) continue;

            // Step 1: naya city mila → naya province, BFS se poora group mark
            count++;
            queue<int> q;
            q.push(i);
            vis[i] = true;
            while (!q.empty()) {
                int u = q.front();
                q.pop();
                for (int v = 0; v < n; v++) {
                    if (isConnected[u][v] == 1 && !vis[v]) {   // matrix row = neighbours
                        vis[v] = true;
                        q.push(v);
                    }
                }
            }
        }
        return count;
    }
};
