import java.util.Arrays;

class Solution {
    public int largestElement(int[] arr) {
        Arrays.sort(arr);             // ascending order
        return arr[arr.length - 1];   // last element is the largest
    }
}
