class Solution {
    void solve(vector<int>& arr, int l, int r) {
        if (l >= r) return;               // pointers met: done
        swap(arr[l], arr[r]);             // swap the ends
        solve(arr, l + 1, r - 1);         // reverse the inside
    }
public:
    void reverseArray(vector<int>& arr) {
        solve(arr, 0, (int)arr.size() - 1);
    }
};
