class Solution {
    public int largestElement(int[] arr) {
        int max = arr[0];   // Step 1: pehla element = abhi ka max

        for (int i = 1; i < arr.length; i++) {   // Step 2: baaki sab dekho
            if (arr[i] > max) {                  // bada mila (5 > 2) → max update
                max = arr[i];
            }
        }

        return max;   // Step 3
    }
}
