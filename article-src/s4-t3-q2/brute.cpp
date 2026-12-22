class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        for (auto& row : matrix)
            for (int v : row)
                if (v == target) return true;   // har cell check
        return false;
    }
};
