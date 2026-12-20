class Solution {
public:
    bool checkSubsequenceSum(vector<int>& arr, int k) {
        int n = arr.size();
        for (int mask = 1; mask < (1 << n); mask++) {          // every non-empty subsequence
            int sum = 0;
            for (int i = 0; i < n; i++) if (mask >> i & 1) sum += arr[i];
            if (sum == k) return true;
        }
        return false;
    }
};
