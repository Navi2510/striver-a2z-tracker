import java.util.*;

class Solution {
    private void solve(int i, List<Integer> out) {
        if (i < 1) return;   // Step 1: base case: f(0) → stop

        out.add(i);   // Step 2: pehle khud print (5, 4, ...)

        solve(i - 1, out);   // Step 3: phir i-1 .. 1
    }

    public List<Integer> printNToOne(int n) {
        List<Integer> out = new ArrayList<>();
        solve(n, out);
        return out;
    }
}
