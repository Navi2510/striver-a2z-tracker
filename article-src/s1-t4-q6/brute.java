import java.util.*;

class Solution {
    public List<Integer> divisors(int n) {
        List<Integer> res = new ArrayList<>();

        for (int i = 1; i <= n; i++) {   // Step 1: 1 se n tak har number

            if (n % i == 0) res.add(i);   // Step 2: divide karta hai to add
        }

        return res;
    }
}
