class Solution {
    private void solve(int[] arr, int l, int r) {
        if (l >= r) return;               // pointers met: done
        int t = arr[l];
        arr[l] = arr[r];
        arr[r] = t;                       // swap the ends
        solve(arr, l + 1, r - 1);         // reverse the inside
    }

    public void reverseArray(int[] arr) {
        solve(arr, 0, arr.length - 1);
    }
}
