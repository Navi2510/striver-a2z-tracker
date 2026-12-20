import java.util.*;

class Solution {
    public int[] nextGreaterElements(int[] nums) {
        int n = nums.length;
        int[] ans = new int[n];
        Stack<Integer> st = new Stack<>();
        for (int i = 2 * n - 1; i >= 0; i--) {            // pretend the array is written twice
            int x = nums[i % n];
            while (!st.isEmpty() && st.peek() <= x) st.pop();
            if (i < n) ans[i] = st.isEmpty() ? -1 : st.peek();   // answer only for the real copy
            st.push(x);
        }
        return ans;
    }
}
