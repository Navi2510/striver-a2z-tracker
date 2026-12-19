class Solution {
    public String removeOuterParentheses(String s) {
        StringBuilder ans = new StringBuilder();
        int balance = 0, start = 0;
        for (int i = 0; i < s.length(); i++) {
            balance += (s.charAt(i) == '(') ? 1 : -1;
            if (balance == 0) {                       // s[start..i] is one primitive part
                ans.append(s, start + 1, i);          // keep everything except its outer pair
                start = i + 1;
            }
        }
        return ans.toString();
    }
}
