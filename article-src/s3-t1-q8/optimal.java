class Solution {
    public int linearSearch(int[] arr, int target) {
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] == target) {
                return i;                 // first match
            }
        }
        return -1;                        // not present
    }
}
