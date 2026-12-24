import java.util.*;

class Solution {
    public long minCost(int[] arr) {
        PriorityQueue<Long> pq = new PriorityQueue<>();   // min-heap

        for (int x : arr) pq.add((long) x);   // Step 1: saari ropes
        long cost = 0;
        while (pq.size() > 1) {
            long a = pq.poll(), b = pq.poll();   // Step 2: do sabse chhoti
            cost += a + b;                       // jodne ka cost

            pq.add(a + b);   // Step 3: nayi rope heap me
        }
        return cost;
    }
}
