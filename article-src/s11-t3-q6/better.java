import java.util.*;

class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        Map<Integer, Integer> cnt = new HashMap<>();

        for (int x : nums) cnt.merge(x, 1, Integer::sum);                                     // Step 1: count
        PriorityQueue<Integer> pq = new PriorityQueue<>((a, b) -> cnt.get(a) - cnt.get(b));   // min-heap on frequency
        for (int key : cnt.keySet()) {
            pq.add(key);                    // Step 2: daalo
            if (pq.size() > k) pq.poll();   // k se zyada → sabse kam frequency bahar
        }
        int[] ans = new int[k];

        for (int i = 0; i < k; i++) ans[i] = pq.poll();   // Step 3: heap me bache k
        return ans;
    }
}
