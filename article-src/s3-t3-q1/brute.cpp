class Solution {
    long long nCr(int n, int r) {
        long long res = 1;
        for (int i = 0; i < r; i++) {
            res = res * (n - i);                  // multiply the next top term
            res = res / (i + 1);                  // divide the next bottom term (always exact)
        }
        return res;
    }
public:
    vector<vector<int>> generate(int numRows) {
        vector<vector<int>> ans;
        for (int row = 1; row <= numRows; row++) {
            vector<int> temp;
            for (int col = 1; col <= row; col++) {
                temp.push_back((int)nCr(row - 1, col - 1));   // element = (row-1) C (col-1)
            }
            ans.push_back(temp);
        }
        return ans;
    }
};
