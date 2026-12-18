class Solution {
    private void reverse(int[] arr, int start, int end) {
        while (start < end) {
            int t = arr[start];
            arr[start] = arr[end];
            arr[end] = t;
            start++;
            end--;
        }
    }

    public void leftRotate(int[] arr, int d) {
        int n = arr.length;
        d = d % n;
        reverse(arr, 0, d - 1);           // 1. reverse first d
        reverse(arr, d, n - 1);           // 2. reverse the rest
        reverse(arr, 0, n - 1);           // 3. reverse the whole array
    }
}
