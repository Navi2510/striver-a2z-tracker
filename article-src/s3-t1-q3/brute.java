class Solution {
    public boolean isSorted(int[] arr) {
        int n = arr.length;
        // every element must be <= every element after it
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if (arr[j] < arr[i]) {
                    return false;
                }
            }
        }
        return true;
    }
}
