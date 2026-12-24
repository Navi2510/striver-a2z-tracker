import java.util.*;

class Solution {
    public int findKthLargest(int[] nums, int k) {
        PriorityQueue<Integer> pq = new PriorityQueue<>(Collections.reverseOrder());   // max-heap

        for (int x : nums) pq.add(x);   // Step 1: sab daalo

        for (int i = 0; i < k - 1; i++) pq.poll();   // Step 2: k-1 bade nikaalo

        return pq.peek();   // Step 3: ab top = k-th largest
    }
}
