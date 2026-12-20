import java.util.*;

class Solution {
    public List<List<Integer>> factorizeAll(int[] queries) {
        List<List<Integer>> ans = new ArrayList<>();
        for (int n : queries) {
            List<Integer> f = new ArrayList<>();
            for (int i = 2; (long) i * i <= n; i++) {
                while (n % i == 0) { f.add(i); n /= i; }   // trial division
            }
            if (n > 1) f.add(n);
            ans.add(f);
        }
        return ans;
    }
}
