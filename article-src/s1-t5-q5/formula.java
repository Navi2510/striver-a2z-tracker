class Solution {
    public long sumOfN(int n) {
        return (long) n * (n + 1) / 2;   // n(n+1)/2: 3*4/2 = 6 (long taaki overflow na ho)
    }
}
