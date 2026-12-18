import java.util.Arrays;

class Solution {
    public int secondLargestElement(int[] arr) {
        int n = arr.length;
        if (n < 2) return -1;
        Arrays.sort(arr);
        int largest = arr[n - 1];
        // walk left from the end until a value differs from the largest
        for (int i = n - 2; i >= 0; i--) {
            if (arr[i] != largest) {
                return arr[i];
            }
        }
        return -1;                        // all elements equal
    }
}
