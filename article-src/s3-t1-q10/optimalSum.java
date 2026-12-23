class Solution {
    public int missingNumber(int[] a, int N) {
        long expected = (long) N * (N + 1) / 2;   // Step 1: 1+..+N = N(N+1)/2 = 15
        long actual = 0;
        for (int v : a) {
            actual += v;   // Step 2: array ka sum = 12
        }

        return (int) (expected - actual);   // Step 3: 15 - 12 = 3
    }
}
