import java.util.*;

class Solution {
    public String removeKdigits(String num, int k) {
        StringBuilder st = new StringBuilder();            // used as a stack of digits
        for (char c : num.toCharArray()) {
            while (k > 0 && st.length() > 0 && st.charAt(st.length() - 1) > c) {
                st.deleteCharAt(st.length() - 1);          // a bigger digit before a smaller one: remove it
                k--;
            }
            st.append(c);
        }
        st.setLength(st.length() - k);                     // still need removals: cut from the end
        int i = 0;
        while (i < st.length() && st.charAt(i) == '0') i++;   // strip leading zeros
        String ans = st.substring(i);
        return ans.isEmpty() ? "0" : ans;
    }
}
