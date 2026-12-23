import java.util.*;

class Solution {
    private void solve(int i, List<Integer> out) {
        if (i < 1) return;   // Step 1: base case: f(0) → stop

        solve(i - 1, out);   // Step 2: pehle 1..i-1 print hone do

        out.add(i);   // Step 3: wapas aate waqt i print → 1 sabse pehle
    }

    public List<Integer> printOneToN(int n) {
        List<Integer> out = new ArrayList<>();
        solve(n, out);
        return out;
    }
}
