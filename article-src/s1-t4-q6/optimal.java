import java.util.*;

class Solution {
    public List<Integer> divisors(int n) {
        List<Integer> res = new ArrayList<>();
        for (int i = 1; (long) i * i <= n; i++) {      // i up to sqrt(n)
            if (n % i == 0) {
                res.add(i);
                if (n / i != i) res.add(n / i);        // the partner divisor
            }
        }
        Collections.sort(res);
        return res;
    }
}
