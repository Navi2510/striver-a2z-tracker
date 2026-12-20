import java.util.*;

class Solution {
    public List<List<Integer>> factorizeAll(int[] queries) {
        int mx = 2;
        for (int n : queries) mx = Math.max(mx, n);
        int[] spf = new int[mx + 1];               // smallest prime factor of every number
        for (int i = 2; i <= mx; i++) spf[i] = i;
        for (int i = 2; (long) i * i <= mx; i++) {
            if (spf[i] == i) {                     // i is prime
                for (int j = i * i; j <= mx; j += i)
                    if (spf[j] == j) spf[j] = i;   // first prime to reach j is its smallest
            }
        }
        List<List<Integer>> ans = new ArrayList<>();
        for (int n : queries) {
            List<Integer> f = new ArrayList<>();
            while (n > 1) {                        // each step divides by a prime: O(log n)
                f.add(spf[n]);
                n /= spf[n];
            }
            ans.add(f);
        }
        return ans;
    }
}
