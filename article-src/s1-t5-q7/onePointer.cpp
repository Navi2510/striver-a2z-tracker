class Solution {
    void solve(vector<int>& arr, int i) {
        int n = arr.size();

        if (i >= n / 2) return;   // Step 1: middle cross → done

        swap(arr[i], arr[n - i - 1]);   // Step 2: i ko uske mirror n-i-1 se swap

        solve(arr, i + 1);   // Step 3: agla index
    }

public:
    void reverseArray(vector<int>& arr) {
        solve(arr, 0);
    }
};
