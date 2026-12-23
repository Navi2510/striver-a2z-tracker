import java.util.*;

class Solution {
    public String removeKdigits(String num, int k) {
        StringBuilder st = new StringBuilder();   // digits ka stack

        for (char c : num.toCharArray()) {   // Step 1: har digit

            // Step 2: pichhla digit bada → hatao (k bacha ho to)
            while (k > 0 && st.length() > 0 && st.charAt(st.length() - 1) > c) {
                st.deleteCharAt(st.length() - 1);
                k--;
            }

            st.append(c);   // digit rakho
        }

        st.setLength(st.length() - k);   // Step 3: k bacha → end se kaato
        int i = 0;

        while (i < st.length() && st.charAt(i) == '0') i++;   // Step 4: leading zeros hatao
        String ans = st.substring(i);
        return ans.isEmpty() ? "0" : ans;   // khaali → "0"
    }
}
