class Solution {
    public int upperBound(int[] arr, int x) {
        for (int i = 0; i < arr.length; i++) {   // Step 1: left se scan
            if (arr[i] > x) return i;            // pehla index jo condition satisfy kare
        }

        return arr.length;   // koi nahi → n
    }
}
