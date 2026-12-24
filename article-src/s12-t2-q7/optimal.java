import java.util.*;

class Solution {
    public int solve(int[] bt) {
        // Step 1: chhote jobs pehle
        int[] a = bt.clone();
        Arrays.sort(a);
        long time = 0, wait = 0;

        // Step 2: har job ka wait = usse pehle chale jobs ka total
        for (int x : a) {
            wait += time;
            time += x;
        }

        // Step 3: average (floor)
        return (int) (wait / a.length);
    }
}
