class Solution {
public:
    // number of ways to pick from arr[i..] so that sum + picked = k
    int count(int i, int sum, vector<int>& arr, int k) {
        if (sum > k) return 0;                                 // positives only: can't come back down
        if (i == (int)arr.size()) return sum == k ? 1 : 0;
        int pick = count(i + 1, sum + arr[i], arr, k);         // take arr[i]
        int notPick = count(i + 1, sum, arr, k);               // skip arr[i]
        return pick + notPick;
    }
    int countSubsequences(vector<int>& arr, int k) {
        return count(0, 0, arr, k);
    }
};
