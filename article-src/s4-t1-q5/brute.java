class Solution {
    public int[] getFloorAndCeil(int[] arr, int x) {
        int floor = -1, ceil = -1;
        for (int v : arr) {
            if (v <= x) floor = v;                    // last value <= x (sorted)
            if (v >= x && ceil == -1) ceil = v;       // first value >= x
        }
        return new int[]{floor, ceil};
    }
}
