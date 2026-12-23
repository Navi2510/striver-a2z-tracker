class Solution {
    public void insertionSort(int[] arr) {
        int n = arr.length;

        for (int i = 1; i < n; i++) {   // Step 1: arr[0..i-1] sorted hai, ab arr[i] lagana hai
            int j = i;                  // j = naya patta

            while (j > 0 && arr[j - 1] > arr[j]) {   // Step 2: left wala bada hai → aur left khiskao
                int t = arr[j - 1];                  // swap: 24 ko 46 se pehle
                arr[j - 1] = arr[j];
                arr[j] = t;

                j--;   // Step 3: ek kadam left
            }
        }
    }
}
