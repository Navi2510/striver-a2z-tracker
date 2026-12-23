import java.util.*;

class Solution {
    public int[] nextSmallerElement(int[] arr) {
        int n = arr.length;
        int[] ans = new int[n];
        Stack<Integer> st = new Stack<>();

        for (int i = n - 1; i >= 0; i--) {                           // Step 1: right se
            while (!st.isEmpty() && st.peek() >= arr[i]) st.pop();   // chhota nahi → bekaar → pop

            ans[i] = st.isEmpty() ? -1 : st.peek();   // Step 2: top = next smaller

            st.push(arr[i]);   // Step 3: candidate
        }

        return ans;
    }
}
