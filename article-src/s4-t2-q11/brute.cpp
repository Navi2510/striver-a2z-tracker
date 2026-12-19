class Solution {
    // how many parts are needed if no part may exceed maxSum
    int parts(vector<int>& arr, int maxSum) {
        int cnt = 1;
        long long cur = 0;
        for (int v : arr) {
            if (cur + v <= maxSum) cur += v;          // fits in the current part
            else { cnt++; cur = v; }                 // open a new part
        }
        return cnt;
    }
public:
    int minTime(vector<int>& arr, int k) {

        int maxi = 0, sum = 0;
        for (int v : arr) { maxi = max(maxi, v); sum += v; }
        for (int x = maxi; x <= sum; x++) {
            if (parts(arr, x) <= k) return x;       // first limit that needs at most k parts
        }
        return maxi;
    }
};
