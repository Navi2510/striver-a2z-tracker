class Solution {
    public void selectionSort(int[] arr) {
        int n = arr.length;
        for (int i = 0; i < n - 1; i++) {
            int mini = i;                         // index of the smallest in arr[i..n-1]
            for (int j = i + 1; j < n; j++) {
                if (arr[j] < arr[mini]) mini = j;
            }
            int t = arr[i];                       // put it at position i
            arr[i] = arr[mini];
            arr[mini] = t;
        }
    }
}
