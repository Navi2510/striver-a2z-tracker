class Solution {
    private void insert(int[] arr, int i, int n) {
        if (i == n) return;   // Step 1: base case: saare elements lag gaye
        int j = i;

        while (j > 0 && arr[j - 1] > arr[j]) {   // Step 2: arr[i] ko left khiskao jab tak left wala bada
            int t = arr[j - 1];                  // swap
            arr[j - 1] = arr[j];
            arr[j] = t;
            j--;
        }

        insert(arr, i + 1, n);   // Step 3: agla element agli call me
    }

    public void insertionSort(int[] arr) {
        insert(arr, 0, arr.length);
    }
}
