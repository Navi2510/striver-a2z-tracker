import java.util.*;

class Solution {
    public List<List<Integer>> factorizeAll(int[] queries) {
        int mx = 2;   // Step 1: sabse bada query
        for (int n : queries) mx = Math.max(mx, n);
        int[] spf = new int[mx + 1];
        for (int i = 2; i <= mx; i++) spf[i] = i;   // shuru me har number ka spf khud
        for (int i = 2; (long) i * i <= mx; i++) {
            if (spf[i] == i) {   // Step 2: sieve: i prime hai
                for (int j = i * i; j <= mx; j += i)
                    if (spf[j] == j) spf[j] = i;   // j tak pahunchne wala pehla prime = uska smallest
            }
        }

        List<List<Integer>> ans = new ArrayList<>();
        for (int n : queries) {
            List<Integer> f = new ArrayList<>();

            while (n > 1) {   // Step 3: har query: spf se divide karte jao
                f.add(spf[n]);
                n /= spf[n];   // 12 → 6 → 3 → 1
            }

            ans.add(f);
        }

        return ans;
    }
}
