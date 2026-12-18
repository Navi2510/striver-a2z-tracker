class Solution {
    public void rotateByOne(int[] arr) {
        int n = arr.length;
        int[] temp = new int[n];
        for (int i = 1; i < n; i++) {
            temp[i - 1] = arr[i];         // everyone moves one step left
        }
        temp[n - 1] = arr[0];             // first element goes to the end
        for (int i = 0; i < n; i++) {
            arr[i] = temp[i];             // copy back
        }
    }
}
