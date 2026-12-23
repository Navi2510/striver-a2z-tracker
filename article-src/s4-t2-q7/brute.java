class Solution {
    public int findKthPositive(int[] arr, int k) {
        for (int v : arr) {
            if (v <= k)

                k++;   // Step 1: value raaste me → answer ek aage
            else
                break;   // v bada → answer mil gaya
        }

        return k;
    }
}
