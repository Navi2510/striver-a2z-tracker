import java.util.*;

class Solution {
    public int findKthLargest(int[] nums, int k) {
        PriorityQueue<Integer> pq = new PriorityQueue<>();   // min-heap: sirf k sabse bade
        for (int x : nums) {
            pq.add(x);   // Step 1: daalo

            if (pq.size() > k) pq.poll();   // Step 2: k se zyada → sabse chhota bahar
        }

        return pq.peek();   // Step 3: k bado me sabse chhota = k-th largest
    }
}
