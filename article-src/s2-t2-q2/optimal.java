class Solution {
    private void bubble(int[] arr, int n) {
        if (n == 1) return;   // Step 1: base case: ek element → sorted
        boolean swapped = false;

        for (int j = 0; j < n - 1; j++) {   // Step 2: ek pass: max ko index n-1 tak le jao
            if (arr[j] > arr[j + 1]) {
                int t = arr[j];   // galat order → swap
                arr[j] = arr[j + 1];
                arr[j + 1] = t;
                swapped = true;   // swap hua
            }
        }

        if (!swapped) return;   // koi swap nahi → sorted → stop

        bubble(arr, n - 1);   // Step 3: ab pehle n-1 elements sort karo
    }

    public void bubbleSort(int[] arr) {
        if (arr.length > 0) bubble(arr, arr.length);
    }
}
