import java.util.*;

class Solution {
    public int[] replaceWithRank(int[] arr) {
        PriorityQueue<Integer> pq = new PriorityQueue<>();   // min-heap: chhote se bade

        for (int x : arr) pq.add(x);   // Step 1: sab heap me
        Map<Integer, Integer> rank = new HashMap<>();
        int r = 1;
        while (!pq.isEmpty()) {
            int x = pq.poll();                            // Step 2: chhote se bada nikaalo
            if (!rank.containsKey(x)) rank.put(x, r++);   // naya value → agla rank (duplicate same rank)
        }
        int[] ans = new int[arr.length];

        for (int i = 0; i < arr.length; i++) ans[i] = rank.get(arr[i]);   // Step 3: map se rank
        return ans;
    }
}
