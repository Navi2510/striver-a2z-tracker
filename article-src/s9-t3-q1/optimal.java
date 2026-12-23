import java.util.*;

class Solution {
    public int[] nextGreaterElement(int[] nums1, int[] nums2) {
        Map<Integer, Integer> nge = new HashMap<>();
        Stack<Integer> st = new Stack<>();

        for (int i = nums2.length - 1; i >= 0; i--) {                  // Step 1: right se chalo
            while (!st.isEmpty() && st.peek() <= nums2[i]) st.pop();   // jo chhote/equal hain wo kabhi NGE nahi banenge → pop

            nge.put(nums2[i], st.isEmpty() ? -1 : st.peek());   // Step 2: top = next greater (khaali → -1)

            st.push(nums2[i]);   // Step 3: khud candidate
        }

        int[] ans = new int[nums1.length];
        // map se answers
        for (int i = 0; i < nums1.length; i++) ans[i] = nge.get(nums1[i]);
        return ans;
    }
}
