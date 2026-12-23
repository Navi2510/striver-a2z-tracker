import java.util.Arrays;

class Solution {
    public int secondLargestElement(int[] arr) {
        int n = arr.length;
        if (n < 2) return -1;   // 2 se kam element → second nahi

        Arrays.sort(arr);           // Step 1: sort
        int largest = arr[n - 1];   // last = largest (35)

        for (int i = n - 2; i >= 0; i--) {   // Step 2: end se peeche jao
            if (arr[i] != largest) {         // pehli value jo largest se alag → wahi second
                return arr[i];
            }
        }

        return -1;   // sab equal
    }
}
