class Solution {
    vector<int> generateRow(int row) {
        vector<int> ansRow;
        long long ans = 1;
        ansRow.push_back(1);                      // first element is always 1
        for (int col = 1; col < row; col++) {
            ans = ans * (row - col);              // next = prev * (row - col) / col
            ans = ans / col;
            ansRow.push_back((int)ans);
        }
        return ansRow;
    }
public:
    vector<vector<int>> generate(int numRows) {
        vector<vector<int>> ans;
        for (int row = 1; row <= numRows; row++) {
            ans.push_back(generateRow(row));
        }
        return ans;
    }
};
