class Solution {
public:
    vector<vector<int>> floydWarshall(vector<vector<int>>& mat) {
        int n = mat.size();
        const int INF = 1e9;
        vector<vector<int>> d(n, vector<int>(n));

        // Step 1: −1 (edge nahi) → ∞
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++) d[i][j] = (mat[i][j] == -1 && i != j) ? INF : (i == j ? 0 : mat[i][j]);

        // Step 2: har node k ko "beech ka stop" maan ke try karo: i → k → j
        for (int k = 0; k < n; k++)
            for (int i = 0; i < n; i++)
                for (int j = 0; j < n; j++)
                    if (d[i][k] < INF && d[k][j] < INF && d[i][k] + d[k][j] < d[i][j]) d[i][j] = d[i][k] + d[k][j];

        // Step 3: ∞ wapas −1
        for (auto& row : d)
            for (int& x : row)
                if (x >= INF) x = -1;
        return d;
    }
};
