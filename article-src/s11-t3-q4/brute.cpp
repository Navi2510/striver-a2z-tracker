class Solution {
public:
    vector<int> maxCombinations(vector<int> a, vector<int> b, int k) {
        vector<int> sums;
        for (int x : a)

            for (int y : b) sums.push_back(x + y);   // Step 1: saare n*n sums

        sort(sums.rbegin(), sums.rend());   // Step 2: bade se chhote

        return vector<int>(sums.begin(), sums.begin() + k);   // Step 3: pehle k
    }
};
