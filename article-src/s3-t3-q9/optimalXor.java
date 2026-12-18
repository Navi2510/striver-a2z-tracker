class Solution {
    public int[] findMissingRepeatingNumbers(int[] a) {
        int n = a.length, xr = 0;
        for (int i = 0; i < n; i++) {
            xr ^= a[i];
            xr ^= (i + 1);                                // xr = X ^ Y at the end
        }
        int bit = xr & -xr;                               // lowest set bit: X and Y differ here
        int one = 0, zero = 0;
        for (int i = 0; i < n; i++) {                     // split array values by that bit
            if ((a[i] & bit) != 0) one ^= a[i]; else zero ^= a[i];
            if (((i + 1) & bit) != 0) one ^= (i + 1); else zero ^= (i + 1);
        }
        int cnt = 0;
        for (int v : a) if (v == zero) cnt++;             // which one repeats?
        if (cnt == 2) return new int[]{zero, one};
        return new int[]{one, zero};
    }
}
