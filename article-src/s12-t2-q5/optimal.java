import java.util.*;

class Solution {
    public int[] jobSequencing(int[] deadline, int[] profit) {
        int n = deadline.length;
        Integer[] idx = new Integer[n];
        for (int i = 0; i < n; i++) idx[i] = i;

        // Step 1: deadline ke order me jobs
        Arrays.sort(idx, (a, b) -> deadline[a] - deadline[b]);
        PriorityQueue<Integer> pq = new PriorityQueue<>();   // chune hue jobs ke profits (min top)

        // Step 2: job lo; din kam pad gaye to sabse kam profit wala hatao
        for (int i : idx) {
            pq.add(profit[i]);
            if (pq.size() > deadline[i]) pq.poll();   // d din me max d jobs
        }

        // Step 3: heap me bache jobs = answer
        int total = 0;
        for (int p : pq) total += p;
        return new int[] {pq.size(), total};
    }
}
