class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>& matrix) {
        vector<int> ans;
        int top = 0, bottom = (int)matrix.size() - 1, left = 0, right = (int)matrix[0].size() - 1;   // Step 1: chaar diwaarein
        while (top <= bottom && left <= right) {   // Step 2: jab tak layer bachi
            for (int j = left; j <= right; j++) ans.push_back(matrix[top][j]);   // → top row: 1 2 3
            top++;   // top andar
            for (int i = top; i <= bottom; i++) ans.push_back(matrix[i][right]);   // ↓ right column: 6 9
            right--;   // right andar
            if (top <= bottom) {   // row bachi ho tabhi (double read se bacho)
                for (int j = right; j >= left; j--) ans.push_back(matrix[bottom][j]);
                bottom--;   // ← bottom row padhi, bottom andar
            }
            if (left <= right) {   // column bacha ho tabhi
                for (int i = bottom; i >= top; i--) ans.push_back(matrix[i][left]);
                left++;   // ↑ left column padha, left andar
            }
        }
        return ans;
    }
};
