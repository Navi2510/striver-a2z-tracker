class Solution {
public:
    bool solve(int i, int sum, vector<int>& arr, int k) {
        if (sum == k && sum != 0) return true;                 // found (non-empty because positives)
        if (i == (int)arr.size() || sum > k) return false;     // nothing left / overshoot
        if (solve(i + 1, sum + arr[i], arr, k)) return true;   // pick -> stop as soon as one works
        return solve(i + 1, sum, arr, k);                      // not pick
    }
    bool checkSubsequenceSum(vector<int>& arr, int k) {
        return solve(0, 0, arr, k);
    }
};
