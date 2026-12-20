import java.util.*;

class Solution {
    public List<Integer> divisors(int n) {
        List<Integer> small = new ArrayList<>(), big = new ArrayList<>();
        for (int i = 1; (long) i * i <= n; i++) {
            if (n % i == 0) {
                small.add(i);                      // i <= sqrt(n)
                if (i != n / i) big.add(n / i);    // its partner >= sqrt(n)
            }
        }
        Collections.reverse(big);                  // partners came out in decreasing order
        small.addAll(big);
        return small;
    }
}
