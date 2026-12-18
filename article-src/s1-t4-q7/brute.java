class Solution {
    public boolean isPrime(int n) {
        int cnt = 0;
        for (int i = 1; i <= n; i++) {
            if (n % i == 0) cnt++;                     // count all divisors
        }
        return cnt == 2;                               // only 1 and n
    }
}
