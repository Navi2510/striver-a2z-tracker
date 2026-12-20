import java.util.*;

class Solution {
    private boolean isPrime(int x) {
        if (x < 2) return false;
        for (int i = 2; (long) i * i <= x; i++) if (x % i == 0) return false;
        return true;
    }
    public List<Integer> primeFactors(int n) {
        List<Integer> ans = new ArrayList<>();
        for (int i = 2; i <= n; i++) {
            if (n % i == 0 && isPrime(i)) ans.add(i);   // a divisor that is prime
        }
        return ans;
    }
}
