import java.util.*;

class Solution {
    private void solve(int i, int n, List<Integer> out) {
        if (i > n) return;   // Step 1: base case: f(6) → stop

        solve(i + 1, n, out);   // Step 2: pehle n .. i+1 print hone do

        out.add(i);   // Step 3: wapas aate waqt i → 5 sabse pehle
    }

    public List<Integer> printNToOne(int n) {
        List<Integer> out = new ArrayList<>();
        solve(1, n, out);
        return out;
    }
}
