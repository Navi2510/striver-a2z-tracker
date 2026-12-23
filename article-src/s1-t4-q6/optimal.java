import java.util.*;

class Solution {
    public List<Integer> divisors(int n) {
        List<Integer> res = new ArrayList<>();

        for (int i = 1; (long) i * i <= n; i++) {   // Step 1: sirf i*i <= n tak (36 ke liye i = 1..6)
            if (n % i == 0) {                       // i divisor hai
                res.add(i);

                if (n / i != i) res.add(n / i);   // Step 2: partner 36/i bhi add, par 6*6 me 6 do baar nahi
            }
        }

        Collections.sort(res);   // Step 3: pairs ulte order me aaye the, sort karo
        return res;
    }
}
