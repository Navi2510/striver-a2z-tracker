class Solution {
    private int partition(int[] arr, int low, int high) {
        int pivot = arr[low];                     // first element as pivot
        int i = low, j = high;
        while (i < j) {
            while (i <= high - 1 && arr[i] <= pivot) i++;   // find something > pivot
            while (j >= low + 1 && arr[j] > pivot) j--;     // find something <= pivot
            if (i < j) {
                int t = arr[i]; arr[i] = arr[j]; arr[j] = t;
            }
        }
        int t = arr[low]; arr[low] = arr[j]; arr[j] = t;   // pivot to its final place
        return j;
    }

    private void qs(int[] arr, int low, int high) {
        if (low < high) {
            int p = partition(arr, low, high);
            qs(arr, low, p - 1);                  // left of pivot
            qs(arr, p + 1, high);                 // right of pivot
        }
    }

    public void quickSort(int[] arr) {
        qs(arr, 0, arr.length - 1);
    }
}
