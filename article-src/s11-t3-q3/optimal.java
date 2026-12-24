import java.util.*;

class KthLargest {
    private int k;
    private PriorityQueue<Integer> pq = new PriorityQueue<>();   // min-heap: sirf k sabse bade

    public KthLargest(int k, int[] nums) {
        this.k = k;
        for (int x : nums) add(x);
    }

    public int add(int val) {
        pq.add(val);   // Step 1: daalo

        if (pq.size() > k) pq.poll();   // Step 2: k se zyada → sabse chhota bahar

        return pq.peek();   // Step 3: top = k-th largest
    }
}
