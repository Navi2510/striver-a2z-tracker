import java.util.*;

class Solution {
    public List<Integer> primeFactors(int n) {
        List<Integer> ans = new ArrayList<>();

        for (int i = 2; i <= n; i++) {   // Step 1: 2 se
            if (n % i == 0) {
                ans.add(i);   // bacha sabse chhota divisor hamesha prime

                while (n % i == 0) n /= i;   // Step 2: use poora hatao: 60 → 15
            }
        }

        return ans;
    }
}
