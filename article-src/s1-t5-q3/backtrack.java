import java.util.*;

class Solution {
    private void solve(int i, List<Integer> out) {
        if (i < 1) return;                // base case
        solve(i - 1, out);                // first print 1..i-1
        out.add(i);                       // then i, while returning
    }

    public List<Integer> printOneToN(int n) {
        List<Integer> out = new ArrayList<>();
        solve(n, out);
        return out;
    }
}
