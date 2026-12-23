class Solution {
    public int secondLargestElement(int[] arr) {
        int largest = arr[0];   // Step 1: pass 1 → largest dhoondo
        for (int i = 1; i < arr.length; i++) {
            if (arr[i] > largest) largest = arr[i];
        }

        int second = -1;   // Step 2: pass 2 → largest ke alawa sabse badi
        for (int i = 0; i < arr.length; i++) {
            if (arr[i] > second && arr[i] != largest) {   // largest ko skip karo
                second = arr[i];
            }
        }

        return second;
    }
}
