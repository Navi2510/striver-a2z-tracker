class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int n = matrix.size(), m = matrix[0].size();

        int row = 0, col = m - 1;   // Step 1: top-right corner (11)

        while (row < n && col >= 0) {                      // Step 2: matrix ke andar tak
            if (matrix[row][col] == target) return true;   // mila
            if (matrix[row][col] < target)
                row++;   // chhota → is row me left sab aur chhote → neeche jao
            else
                col--;   // bada → is column me neeche sab bade → left jao
        }

        return false;
    }
};
