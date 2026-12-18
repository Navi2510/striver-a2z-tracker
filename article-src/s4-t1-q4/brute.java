class Solution {
    public int searchInsert(int[] arr, int x) {
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] >= x) return i;                         // first index that satisfies
        }
        return arr.length;                            // none: answer is n
    }
}
