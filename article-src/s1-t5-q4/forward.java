import java.util.*;

class Solution {
    private void solve(int i, List<Integer> out) {
        if (i < 1) return;                // base case
        out.add(i);                       // print i first
        solve(i - 1, out);                // then i-1 .. 1
    }

    public List<Integer> printNToOne(int n) {
        List<Integer> out = new ArrayList<>();
        solve(n, out);
        return out;
    }
}
