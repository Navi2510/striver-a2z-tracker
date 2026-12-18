class Solution {
    public int missingNumber(int[] a, int N) {
        long expected = (long) N * (N + 1) / 2;   // 1 + 2 + ... + N
        long actual = 0;
        for (int v : a) {
            actual += v;
        }
        return (int) (expected - actual);
    }
}
