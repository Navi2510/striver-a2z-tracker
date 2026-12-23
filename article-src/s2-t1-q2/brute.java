class Solution {
    public void bubbleSort(int[] arr) {
        int n = arr.length;

        for (int i = n - 1; i >= 1; i--) {   // Step 1: har pass ke baad last wala final, isliye range chhoti

            for (int j = 0; j < i; j++) {    // Step 2: neighbours compare karte jao
                if (arr[j] > arr[j + 1]) {   // galat order: 46 > 24
                    int t = arr[j];          // swap → bada right ki taraf
                    arr[j] = arr[j + 1];
                    arr[j + 1] = t;
                }
            }
        }
    }
}
