import java.util.*;

class Solution {
    public List<Integer> divisors(int n) {
        List<Integer> small = new ArrayList<>(), big = new ArrayList<>();

        for (int i = 1; (long) i * i <= n; i++) {   // Step 1: sirf √n tak
            if (n % i == 0) {
                small.add(i);   // chhota divisor (≤ √n)

                if (i != n / i) big.add(n / i);   // Step 2: partner n/i (6*6 me ek hi baar)
            }
        }

        Collections.reverse(big);   // Step 3: partners ulte aaye the → reverse karke jodo
        small.addAll(big);
        return small;
    }
}
