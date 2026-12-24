class Solution {
public:
    int removeStones(vector<vector<int>>& stones) {
        int n = stones.size();
        vector<bool> vis(n, false);
        int comps = 0;

        // Step 1: stones jo same row ya column me → jude; DFS se groups
        for (int i = 0; i < n; i++) {
            if (!vis[i]) {
                comps++;
                dfs(i, stones, vis);
            }
        }

        // Step 2: har group me ek stone bachta → n − groups hata sakte
        return n - comps;
    }

    void dfs(int i, vector<vector<int>>& s, vector<bool>& vis) {
        vis[i] = true;
        for (int j = 0; j < (int)s.size(); j++)
            if (!vis[j] && (s[i][0] == s[j][0] || s[i][1] == s[j][1])) dfs(j, s, vis);
    }
};
