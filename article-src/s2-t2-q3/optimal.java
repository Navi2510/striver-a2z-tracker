class Solution {
    private void insert(int[] arr, int i, int n) {
        if (i == n) return;                       // every element placed
        int j = i;
        while (j > 0 && arr[j - 1] > arr[j]) {    // place arr[i] in arr[0..i]
            int t = arr[j - 1];
            arr[j - 1] = arr[j];
            arr[j] = t;
            j--;
        }
        insert(arr, i + 1, n);                    // next element
    }

    public void insertionSort(int[] arr) {
        insert(arr, 0, arr.length);
    }
}
