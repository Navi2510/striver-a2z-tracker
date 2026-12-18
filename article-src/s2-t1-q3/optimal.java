class Solution {
    public void insertionSort(int[] arr) {
        int n = arr.length;
        for (int i = 1; i < n; i++) {             // arr[0..i-1] is sorted
            int j = i;
            while (j > 0 && arr[j - 1] > arr[j]) {   // move arr[i] left to its place
                int t = arr[j - 1];
                arr[j - 1] = arr[j];
                arr[j] = t;
                j--;
            }
        }
    }
}
