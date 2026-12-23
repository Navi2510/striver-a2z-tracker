class Solution {
public:
    bool checkSubsequenceSum(vector<int>& arr, int k) {
        int n = arr.size();

        for (int mask = 1; mask < (1 << n); mask++) {   // Step 1: har non-empty subsequence
            int sum = 0;
            for (int i = 0; i < n; i++)
                if (mask >> i & 1) sum += arr[i];

            if (sum == k) return true;   // Step 2: mila → true
        }

        return false;
    }
};
