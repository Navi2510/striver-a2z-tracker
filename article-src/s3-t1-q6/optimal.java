class Solution {
    private void reverse(int[] arr, int start, int end) {
        while (start < end) {   // reverse helper: dono ends swap karte andar aao
            int t = arr[start];
            arr[start] = arr[end];
            arr[end] = t;
            start++;
            end--;
        }
    }

    public void leftRotate(int[] arr, int d) {
        int n = arr.length;

        d = d % n;   // Step 1: extra rotations hatao

        reverse(arr, 0, d - 1);   // Step 2: pehle d reverse: [3,2,1,...]

        reverse(arr, d, n - 1);   // Step 3: baaki reverse: [...,7,6,5,4]

        reverse(arr, 0, n - 1);   // Step 4: poora reverse → [4,5,6,7,1,2,3]
    }
}
