class Solution {
    public int largestElement(int[] arr) {
        int max = arr[0];                 // first element = current max
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] > max) {           // found something bigger
                max = arr[i];
            }
        }
        return max;
    }
}
