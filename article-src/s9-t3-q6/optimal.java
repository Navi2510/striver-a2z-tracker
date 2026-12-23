import java.util.*;

class Solution {
    public int sumSubarrayMins(int[] arr) {
        final long MOD = 1_000_000_007L;
        int n = arr.length;
        int[] pse = new int[n], nse = new int[n];
        Stack<Integer> st = new Stack<>();

        // Step 1: previous smaller (strict) ka index
        for (int i = 0; i < n; i++) {
            while (!st.isEmpty() && arr[st.peek()] >= arr[i]) st.pop();
            pse[i] = st.isEmpty() ? -1 : st.peek();   // left me pehla chhota (nahi to -1)
            st.push(i);
        }

        st.clear();

        for (int i = n - 1; i >= 0; i--) {   // Step 2: next smaller-or-equal (double count se bacho)
            while (!st.isEmpty() && arr[st.peek()] > arr[i]) st.pop();
            nse[i] = st.isEmpty() ? n : st.peek();   // right me pehla chhota/equal (nahi to n)
            st.push(i);
        }

        long sum = 0;
        for (int i = 0; i < n; i++) {
            long left = i - pse[i], right = nse[i] - i;        // Step 3: left choices × right choices = kitne subarrays me arr[i] min
            sum = (sum + left * right % MOD * arr[i]) % MOD;   // value × count jodo
        }

        return (int) sum;
    }
}
