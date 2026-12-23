class Solution {
    public void leftRotate(int[] arr, int d) {
        int n = arr.length;
        d = d % n;   // extra rotations hatao
        int[] temp = new int[d];
        for (int i = 0; i < d; i++) {
            temp[i] = arr[i];   // Step 1: pehle d save: [1,2,3]
        }

        for (int i = d; i < n; i++) {
            arr[i - d] = arr[i];   // Step 2: baaki d step left
        }

        for (int i = 0; i < d; i++) {
            arr[n - d + i] = temp[i];   // Step 3: saved wale end me
        }
    }
}
