class Solution {
public:
    int count(int i, int sum, vector<int>& arr, int k) {
        if (sum > k) return 0;                               // positives: k cross → wapas nahi aayega
        if (i == (int)arr.size()) return sum == k ? 1 : 0;   // base case: sab decide → sum k? 1 : 0

        int pick = count(i + 1, sum + arr[i], arr, k);   // Step 1: arr[i] lo

        int notPick = count(i + 1, sum, arr, k);   // Step 2: arr[i] chhodo

        return pick + notPick;   // Step 3: dono ke ways jodo
    }

    int countSubsequences(vector<int>& arr, int k) {
        return count(0, 0, arr, k);
    }
};
