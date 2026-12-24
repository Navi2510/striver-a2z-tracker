import java.util.*;

class Solution {
    public int[] sortKSorted(int[] arr, int k) {
        int n = arr.length, idx = 0;
        int[] ans = new int[n];
        PriorityQueue<Integer> pq = new PriorityQueue<>();   // min-heap me max k+1 elements
        for (int x : arr) {
            pq.add(x);   // Step 1: window me daalo

            if (pq.size() > k) ans[idx++] = pq.poll();   // Step 2: k+1 ho gaye → sabse chhota apni final jagah
        }

        while (!pq.isEmpty()) ans[idx++] = pq.poll();   // Step 3: bache hue order me
        return ans;
    }
}
