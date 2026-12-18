class Solution {
    public int[] findMissingRepeatingNumbers(int[] a) {
        int n = a.length, repeating = -1, missing = -1;
        for (int x = 1; x <= n; x++) {
            int cnt = 0;
            for (int v : a) if (v == x) cnt++;            // how many times x appears
            if (cnt == 2) repeating = x;
            else if (cnt == 0) missing = x;
            if (repeating != -1 && missing != -1) break;
        }
        return new int[]{repeating, missing};
    }
}
