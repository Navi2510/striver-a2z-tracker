class Solution {
    public void bubbleSort(int[] arr) {
        int n = arr.length;
        for (int i = n - 1; i >= 1; i--) {        // arr[i+1..n-1] is already in place
            for (int j = 0; j < i; j++) {
                if (arr[j] > arr[j + 1]) {        // neighbours out of order
                    int t = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = t;
                }
            }
        }
    }
}
