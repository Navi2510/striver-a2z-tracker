import java.util.*;

class Solution {
    private void solve(int i, int n, String name, List<String> out) {
        if (i > n) return;                // base case: printed n times
        out.add(name);                    // "print"
        solve(i + 1, n, name, out);       // ask for the rest
    }

    public List<String> printNameNTimes(String name, int n) {
        List<String> out = new ArrayList<>();
        solve(1, n, name, out);
        return out;
    }
}
