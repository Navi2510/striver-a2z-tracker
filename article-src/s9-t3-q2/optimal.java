import java.util.*;

class Solution {
    public int[] nextGreaterElements(int[] nums) {
        int n = nums.length;
        int[] ans = new int[n];
        Stack<Integer> st = new Stack<>();

        for (int i = 2 * n - 1; i >= 0; i--) {                  // Step 1: array do baar maano, right se
            int x = nums[i % n];                                // i % n = asli index
            while (!st.isEmpty() && st.peek() <= x) st.pop();   // jo chhote/equal hain wo kabhi NGE nahi banenge → pop

            if (i < n) ans[i] = st.isEmpty() ? -1 : st.peek();   // Step 2: sirf asli copy ka answer

            st.push(x);   // Step 3: candidate
        }

        return ans;
    }
}
