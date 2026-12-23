class Solution {
public:
    int rowWithMax1s(vector<vector<int>>& mat) {
        int n = mat.size(), m = mat[0].size();

        int col = m - 1, index = -1;   // Step 1: top-right corner se

        for (int i = 0; i < n; i++) {                // Step 2: har row
            while (col >= 0 && mat[i][col] == 1) {   // 1 pe left chalo
                col--;
                index = i;   // is row me upar walon se zyada 1s
            }
        }

        return index;
    }
};
