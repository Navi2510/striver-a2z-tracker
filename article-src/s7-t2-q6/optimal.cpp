class Solution {
public:
    bool solve(int i, int sum, vector<int>& arr, int k) {
        if (sum == k && sum != 0) return true;               // base case: k mila
        if (i == (int)arr.size() || sum > k) return false;   // khatam / overshoot → false

        if (solve(i + 1, sum + arr[i], arr, k)) return true;   // Step 1: pick → chal gaya to turant true

        return solve(i + 1, sum, arr, k);   // Step 2: not pick
    }

    bool checkSubsequenceSum(vector<int>& arr, int k) {
        return solve(0, 0, arr, k);
    }
};
