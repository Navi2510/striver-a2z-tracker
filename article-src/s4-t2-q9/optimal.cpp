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
    int findPages(vector<int>& arr, int k) {
        if (k > (int) arr.size()) return -1;          // every student needs a book
        int maxi = 0, sum = 0;
        for (int v : arr) { maxi = max(maxi, v); sum += v; }
        int low = maxi, high = sum;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (parts(arr, mid) > k) low = mid + 1; // limit too small: too many parts
            else high = mid - 1;                      // fits: try a smaller limit
        }
        return low;
    }
};
