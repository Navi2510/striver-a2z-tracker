class Solution {
    void solve(vector<int>& arr, int i) {
        int n = arr.size();
        if (i >= n / 2) return;           // crossed the middle
        swap(arr[i], arr[n - i - 1]);     // mirror index is n-i-1
        solve(arr, i + 1);
    }
public:
    void reverseArray(vector<int>& arr) {
        solve(arr, 0);
    }
};
