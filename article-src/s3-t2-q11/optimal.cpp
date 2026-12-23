class Solution {
public:
    void setZeroes(vector<vector<int>>& matrix) {
        int n = matrix.size(), m = matrix[0].size();
        int col0 = 1;   // column 0 ka alag flag

        // Step 1: row 0 / column 0 ko marker banao
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (matrix[i][j] == 0) {
                    matrix[i][0] = 0;   // row i mark
                    if (j != 0)
                        matrix[0][j] = 0;   // column j mark
                    else
                        col0 = 0;   // column 0 ka zero flag me
                }
            }
        }

        // Step 2: inner cells marks se bharo
        for (int i = 1; i < n; i++) {
            for (int j = 1; j < m; j++) {
                if (matrix[i][0] == 0 || matrix[0][j] == 0) matrix[i][j] = 0;
            }
        }

        if (matrix[0][0] == 0) {   // Step 3: row 0 (column 0 se pehle, kyunki [0][0] ispe depend)
            for (int j = 0; j < m; j++) matrix[0][j] = 0;
        }

        if (col0 == 0) {   // Step 4: column 0
            for (int i = 0; i < n; i++) matrix[i][0] = 0;
        }
    }
};
