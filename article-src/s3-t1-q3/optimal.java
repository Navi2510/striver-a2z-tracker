class Solution {
    public boolean isSorted(int[] arr) {
        // comparing neighbours is enough
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] < arr[i - 1]) {
                return false;             // a drop breaks the order
            }
        }
        return true;
    }
}
