import java.util.Arrays;

class Solution {
    public int largestElement(int[] arr) {
        Arrays.sort(arr);   // Step 1: chhote se bade sort

        return arr[arr.length - 1];   // Step 2: last wala sabse bada
    }
}
