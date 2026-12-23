class Solution {
    void solve(vector<int>& arr, int l, int r) {
        if (l >= r) return;   // Step 1: base case: l aur r mil gaye → done

        swap(arr[l], arr[r]);   // Step 2: dono ends swap: (0,4) → 1 aur 5

        solve(arr, l + 1, r - 1);   // Step 3: andar wala part reverse karo
    }

public:
    void reverseArray(vector<int>& arr) {
        solve(arr, 0, (int)arr.size() - 1);
    }
};
