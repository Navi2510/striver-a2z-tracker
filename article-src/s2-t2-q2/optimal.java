class Solution {
    private void bubble(int[] arr, int n) {
        if (n == 1) return;                       // one element left: sorted
        boolean swapped = false;
        for (int j = 0; j < n - 1; j++) {         // one pass pushes the max to index n-1
            if (arr[j] > arr[j + 1]) {
                int t = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = t;
                swapped = true;
            }
        }
        if (!swapped) return;                     // already sorted
        bubble(arr, n - 1);                       // sort the first n-1
    }

    public void bubbleSort(int[] arr) {
        if (arr.length > 0) bubble(arr, arr.length);
    }
}
