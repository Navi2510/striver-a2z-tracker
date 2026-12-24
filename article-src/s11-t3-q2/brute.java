import java.util.*;

class Solution {
    public long minCost(int[] arr) {
        List<Long> ropes = new ArrayList<>();
        for (int x : arr) ropes.add((long) x);
        long cost = 0;
        while (ropes.size() > 1) {
            Collections.sort(ropes);   // Step 1: har baar sort

            long a = ropes.remove(0), b = ropes.remove(0);   // Step 2: do sabse chhote
            cost += a + b;                                   // jodne ka cost

            ropes.add(a + b);   // Step 3: nayi rope wapas
        }
        return cost;
    }
}
