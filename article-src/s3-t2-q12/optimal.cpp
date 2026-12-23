class Solution {
public:
    void rotate(vector<vector<int>>& matrix) {
        int n = matrix.size();
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {   // Step 1: transpose: diagonal ke upar wale (i,j) ↔ (j,i)
                swap(matrix[i][j], matrix[j][i]);
            }
        }

        for (int i = 0; i < n; i++) {
            reverse(matrix[i].begin(), matrix[i].end());   // Step 2: har row reverse: [1,4,7] → [7,4,1]
        }
    }
};
