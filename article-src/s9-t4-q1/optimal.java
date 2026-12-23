import java.util.*;

class Solution {
    public int[] maxSlidingWindow(int[] nums, int k) {
        int n = nums.length;
        int[] ans = new int[n - k + 1];
        Deque<Integer> dq = new ArrayDeque<>();   // indices, values front se back decreasing
        for (int i = 0; i < n; i++) {
            // Step 1: front window se bahar → hatao
            if (!dq.isEmpty() && dq.peekFirst() <= i - k) dq.pollFirst();

            // Step 2: chhote/equal ab kabhi max nahi → peeche se hatao
            while (!dq.isEmpty() && nums[dq.peekLast()] <= nums[i]) dq.pollLast();
            dq.offerLast(i);   // index jodo

            if (i >= k - 1) ans[i - k + 1] = nums[dq.peekFirst()];   // Step 3: window poori → front = max
        }

        return ans;
    }
}
