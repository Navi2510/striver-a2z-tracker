class Solution {
    public int[] getFloorAndCeil(int[] arr, int x) {
        int floor = -1, ceil = -1;

        for (int v : arr) {                       // Step 1: ek pass
            if (v <= x) floor = v;                // ≤ x wali last value = floor (sorted)
            if (v >= x && ceil == -1) ceil = v;   // ≥ x wali pehli value = ceil
        }

        return new int[] {floor, ceil};
    }
}
