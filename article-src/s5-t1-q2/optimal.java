class Solution {
    public String reverseWords(String s) {
        StringBuilder ans = new StringBuilder();
        int i = s.length() - 1;
        while (i >= 0) {
            while (i >= 0 && s.charAt(i) == ' ') i--;   // skip spaces
            if (i < 0) break;
            int end = i;                              // last char of a word
            while (i >= 0 && s.charAt(i) != ' ') i--;   // move to the char before the word
            if (ans.length() > 0) ans.append(' ');
            ans.append(s, i + 1, end + 1);            // the word s[i+1..end]
        }
        return ans.toString();
    }
}
