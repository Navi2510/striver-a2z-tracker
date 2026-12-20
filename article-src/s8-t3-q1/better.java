import java.util.*;

class Solution {
    public List<Integer> primeFactors(int n) {
        List<Integer> ans = new ArrayList<>();
        for (int i = 2; i <= n; i++) {
            if (n % i == 0) {
                ans.add(i);                        // smallest divisor left is always prime
                while (n % i == 0) n /= i;         // remove it completely
            }
        }
        return ans;
    }
}
