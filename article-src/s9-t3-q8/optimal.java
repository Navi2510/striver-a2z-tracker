import java.util.*;

class Solution {
    private long contribution(int[] a, boolean isMax) {
        int n = a.length;
        int[] prev = new int[n], next = new int[n];
        Stack<Integer> st = new Stack<>();

        // Step 1: prev bada/chhota ka index
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && (isMax ? a[st.peek()] <= a[i] : a[st.peek()] >= a[i])) st.pop();
            prev[i] = st.isEmpty() ? -1 : st.peek();   // left limit
            st.push(i);
        }

        st.clear();

        for (int i = n - 1; i >= 0; i--) {   // Step 2: next bada/chhota (ek side strict → double count nahi)
            while (!st.isEmpty() && (isMax ? a[st.peek()] < a[i] : a[st.peek()] > a[i])) st.pop();
            next[i] = st.isEmpty() ? n : st.peek();   // right limit
            st.push(i);
        }

        long sum = 0;

        // Step 3: value × (left choices × right choices)
        for (int i = 0; i < n; i++) sum += (long) (i - prev[i]) * (next[i] - i) * a[i];
        return sum;
    }

    public long subArrayRanges(int[] nums) {
        return contribution(nums, true) - contribution(nums, false);   // Σmax - Σmin
    }
}
