import java.util.*;

class Solution {
    private boolean isPrime(int x) {
        if (x < 2) return false;
        for (int i = 2; (long) i * i <= x; i++) if (x % i == 0) return false;
        return true;
    }
    public int countPrimes(int n) {                // primes strictly less than n
        int cnt = 0;
        for (int i = 2; i < n; i++) if (isPrime(i)) cnt++;
        return cnt;
    }
}
