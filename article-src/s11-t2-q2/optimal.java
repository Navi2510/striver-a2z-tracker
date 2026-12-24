import java.util.*;

class Solution {
    public int kthSmallest(int[] arr, int k) {
        PriorityQueue<Integer> pq = new PriorityQueue<>(Collections.reverseOrder());   // max-heap: sirf k sabse chhote
        for (int x : arr) {
            pq.add(x);   // Step 1: daalo

            if (pq.size() > k) pq.poll();   // Step 2: k se zyada → sabse bada bahar
        }

        return pq.peek();   // Step 3: k chhoton me sabse bada = k-th smallest
    }
}
