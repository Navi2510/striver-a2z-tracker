import java.util.*;

class Solution {
    public List<List<Integer>> factorizeAll(int[] queries) {
        List<List<Integer>> ans = new ArrayList<>();

        for (int n : queries) {   // Step 1: har query
            List<Integer> f = new ArrayList<>();
            for (int i = 2; (long) i * i <= n; i++) {
                while (n % i == 0) {   // Step 2: trial division: har factor jitni baar ho
                    f.add(i);
                    n /= i;
                }
            }

            if (n > 1) f.add(n);   // bacha bada prime
            ans.add(f);
        }

        return ans;
    }
}
