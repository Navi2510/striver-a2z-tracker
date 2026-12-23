class Solution {
    public String reverseWords(String s) {
        StringBuilder ans = new StringBuilder();

        int i = s.length() - 1;   // Step 1: right end se
        while (i >= 0) {
            while (i >= 0 && s.charAt(i) == ' ') i--;   // Step 2: spaces skip
            if (i < 0) break;                           // khatam
            int end = i;                                // word ka last char
            while (i >= 0 && s.charAt(i) != ' ') i--;   // word ke pehle tak left chalo
            if (ans.length() > 0) ans.append(' ');      // pehle word ke baad space

            ans.append(s, i + 1, end + 1);   // Step 3: word s[i+1..end] jodo
        }

        return ans.toString();
    }
}
