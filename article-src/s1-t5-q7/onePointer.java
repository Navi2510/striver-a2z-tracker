class Solution {
    private void solve(int[] arr, int i) {
        int n = arr.length;
        if (i >= n / 2) return;           // crossed the middle
        int t = arr[i];
        arr[i] = arr[n - i - 1];
        arr[n - i - 1] = t;               // mirror index is n-i-1
        solve(arr, i + 1);
    }

    public void reverseArray(int[] arr) {
        solve(arr, 0);
    }
}
