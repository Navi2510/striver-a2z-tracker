class Solution {
    private void solve(int[] arr, int l, int r) {
        if (l >= r) return;   // Step 1: base case: l aur r mil gaye → done

        int t = arr[l];   // Step 2: dono ends swap: (0,4) → 1 aur 5
        arr[l] = arr[r];
        arr[r] = t;

        solve(arr, l + 1, r - 1);   // Step 3: andar wala part reverse karo
    }

    public void reverseArray(int[] arr) {
        solve(arr, 0, arr.length - 1);
    }
}
