import java.util.*;

class Solution {
    // sum over all subarrays of (min or max), using contribution of each element
    private long contribution(int[] a, boolean isMax) {
        int n = a.length;
        int[] prev = new int[n], next = new int[n];
        Stack<Integer> st = new Stack<>();
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && (isMax ? a[st.peek()] <= a[i] : a[st.peek()] >= a[i])) st.pop();
            prev[i] = st.isEmpty() ? -1 : st.peek();
            st.push(i);
        }
        st.clear();
        for (int i = n - 1; i >= 0; i--) {
            while (!st.isEmpty() && (isMax ? a[st.peek()] < a[i] : a[st.peek()] > a[i])) st.pop();
            next[i] = st.isEmpty() ? n : st.peek();
            st.push(i);
        }
        long sum = 0;
        for (int i = 0; i < n; i++) sum += (long) (i - prev[i]) * (next[i] - i) * a[i];
        return sum;
    }
    public long subArrayRanges(int[] nums) {
        return contribution(nums, true) - contribution(nums, false);   // sum(max) - sum(min)
    }
}
