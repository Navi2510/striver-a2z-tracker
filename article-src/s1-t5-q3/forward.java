import java.util.*;

class Solution {
    private void solve(int i, int n, List<Integer> out) {
        if (i > n) return;                // base case
        out.add(i);                       // print i first
        solve(i + 1, n, out);             // then the rest
    }

    public List<Integer> printOneToN(int n) {
        List<Integer> out = new ArrayList<>();
        solve(1, n, out);
        return out;
    }
}
