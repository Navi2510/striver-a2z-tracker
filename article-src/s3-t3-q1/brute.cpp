class Solution {
    long long nCr(int n, int r) {
        long long res = 1;
        for (int i = 0; i < r; i++) {
            res = res * (n - i);   // nCr: upar ka agla term multiply
            res = res / (i + 1);   // neeche ka agla term divide (hamesha exact)
        }

        return res;
    }

public:
    vector<vector<int>> generate(int numRows) {
        vector<vector<int>> ans;

        for (int row = 1; row <= numRows; row++) {   // Step 1: har row
            vector<int> temp;

            for (int col = 1; col <= row; col++) {   // Step 2: har column

                temp.push_back((int)nCr(row - 1, col - 1));   // Step 3: value = (row-1)C(col-1)
            }

            ans.push_back(temp);
        }

        return ans;
    }
};
