class Solution {
public:
    vector<int> spiralOrder(vector<vector<int>>& matrix) {
        vector<int> ans;
        int top = 0, bottom = (int)matrix.size() - 1, left = 0, right = (int)matrix[0].size() - 1;
        while (top <= bottom && left <= right) {
            for (int j = left; j <= right; j++) ans.push_back(matrix[top][j]);         // → along top
            top++;
            for (int i = top; i <= bottom; i++) ans.push_back(matrix[i][right]);       // ↓ along right
            right--;
            if (top <= bottom) {
                for (int j = right; j >= left; j--) ans.push_back(matrix[bottom][j]);  // ← along bottom
                bottom--;
            }
            if (left <= right) {
                for (int i = bottom; i >= top; i--) ans.push_back(matrix[i][left]);    // ↑ along left
                left++;
            }
        }
        return ans;
    }
};
