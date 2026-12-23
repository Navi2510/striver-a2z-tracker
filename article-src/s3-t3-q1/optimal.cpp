class Solution {
    vector<int> generateRow(int row) {
        vector<int> ansRow;
        long long ans = 1;
        ansRow.push_back(1);   // row ka pehla element hamesha 1

        for (int col = 1; col < row; col++) {   // Step 2: baaki values pichhli value se
            ans = ans * (row - col);            // next = prev * (row - col) / col: 1*4/1 = 4
            ans = ans / col;                    // divide (exact)
            ansRow.push_back((int)ans);
        }

        return ansRow;
    }

public:
    vector<vector<int>> generate(int numRows) {
        vector<vector<int>> ans;

        for (int row = 1; row <= numRows; row++) {   // Step 1: har row generate karo
            ans.push_back(generateRow(row));
        }

        return ans;
    }
};
