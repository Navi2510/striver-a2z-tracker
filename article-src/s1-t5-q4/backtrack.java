import java.util.*;

class Solution {
    private void solve(int i, int n, List<Integer> out) {
        if (i > n) return;                // base case
        solve(i + 1, n, out);             // first print n .. i+1
        out.add(i);                       // then i, while returning
    }

    public List<Integer> printNToOne(int n) {
        List<Integer> out = new ArrayList<>();
        solve(1, n, out);
        return out;
    }
}
