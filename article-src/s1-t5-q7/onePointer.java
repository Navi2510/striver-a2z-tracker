class Solution {
    private void solve(int[] arr, int i) {
        int n = arr.length;

        if (i >= n / 2) return;   // Step 1: middle cross → done

        int t = arr[i];   // Step 2: i ko uske mirror n-i-1 se swap
        arr[i] = arr[n - i - 1];
        arr[n - i - 1] = t;

        solve(arr, i + 1);   // Step 3: agla index
    }

    public void reverseArray(int[] arr) {
        solve(arr, 0);
    }
}
