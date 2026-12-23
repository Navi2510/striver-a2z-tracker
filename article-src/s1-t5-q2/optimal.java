import java.util.*;

class Solution {
    private void solve(int i, int n, String name, List<String> out) {
        if (i > n) return;   // Step 1: base case: n baar ho gaya → stop

        out.add(name);   // Step 2: is call ka kaam: ek baar print

        solve(i + 1, n, name, out);   // Step 3: baaki (n - i) baar agli call karegi
    }

    public List<String> printNameNTimes(String name, int n) {
        List<String> out = new ArrayList<>();
        solve(1, n, name, out);   // i = 1 se shuru
        return out;
    }
}
