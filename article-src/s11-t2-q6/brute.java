import java.util.*;

class Solution {
    public int leastInterval(char[] tasks, int n) {
        int[] cnt = new int[26];
        for (char c : tasks) cnt[c - 'A']++;
        PriorityQueue<Integer> pq = new PriorityQueue<>(Collections.reverseOrder());   // max-heap of counts
        for (int c : cnt)
            if (c > 0) pq.add(c);
        Queue<int[]> cool = new LinkedList<>();   // {bacha count, kis time pe wapas aa sakta}
        int time = 0;
        while (!pq.isEmpty() || !cool.isEmpty()) {
            time++;   // Step 1: ek time unit
            if (!pq.isEmpty()) {
                int c = pq.poll() - 1;                          // Step 2: sabse zyada bacha task chalao
                if (c > 0) cool.add(new int[] {c, time + n});   // cooldown me daalo
            }

            if (!cool.isEmpty() && cool.peek()[1] == time) pq.add(cool.poll()[0]);   // Step 3: cooldown khatam → wapas heap
        }
        return time;
    }
}
