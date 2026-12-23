import java.util.*;

class Solution {
    private void solve(int i, int n, List<Integer> out) {
        if (i > n) return;   // Step 1: base case: 6 > 5 → stop

        out.add(i);   // Step 2: pehle khud print (1, 2, 3...)

        solve(i + 1, n, out);   // Step 3: phir baaki numbers agli call
    }

    public List<Integer> printOneToN(int n) {
        List<Integer> out = new ArrayList<>();
        solve(1, n, out);
        return out;
    }
}
