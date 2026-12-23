import java.util.*;

class Solution {
    public List<Integer> primeFactors(int n) {
        List<Integer> ans = new ArrayList<>();

        for (int i = 2; (long) i * i <= n; i++) {   // Step 1: sirf √n tak
            if (n % i == 0) {
                ans.add(i);                  // prime factor mila
                while (n % i == 0) n /= i;   // poora hatao
            }
        }

        if (n > 1) ans.add(n);   // Step 2: bacha >1 → khud ek bada prime
        return ans;
    }
}
