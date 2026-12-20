import java.util.*;

class Solution {
    public int sumSubarrayMins(int[] arr) {
        final long MOD = 1_000_000_007L;
        int n = arr.length;
        int[] pse = new int[n], nse = new int[n];
        Stack<Integer> st = new Stack<>();
        for (int i = 0; i < n; i++) {                      // previous smaller (strict)
            while (!st.isEmpty() && arr[st.peek()] >= arr[i]) st.pop();
            pse[i] = st.isEmpty() ? -1 : st.peek();
            st.push(i);
        }
        st.clear();
        for (int i = n - 1; i >= 0; i--) {                 // next smaller or EQUAL (avoids double counting)
            while (!st.isEmpty() && arr[st.peek()] > arr[i]) st.pop();
            nse[i] = st.isEmpty() ? n : st.peek();
            st.push(i);
        }
        long sum = 0;
        for (int i = 0; i < n; i++) {
            long left = i - pse[i], right = nse[i] - i;    // subarrays where arr[i] is the minimum
            sum = (sum + left * right % MOD * arr[i]) % MOD;
        }
        return (int) sum;
    }
}
