class Solution {
    public int[] findMissingRepeatingNumbers(int[] a) {
        long n = a.length;
        long sn = n * (n + 1) / 2;                        // 1 + 2 + ... + n
        long s2n = n * (n + 1) * (2 * n + 1) / 6;         // 1^2 + 2^2 + ... + n^2
        long s = 0, s2 = 0;
        for (int v : a) {
            s += v;
            s2 += (long) v * v;
        }
        long val1 = s - sn;                               // X - Y
        long val2 = (s2 - s2n) / val1;                    // X + Y   (because X^2 - Y^2 = (X - Y)(X + Y))
        long x = (val1 + val2) / 2;                       // repeating
        long y = x - val1;                                // missing
        return new int[]{(int) x, (int) y};
    }
}
