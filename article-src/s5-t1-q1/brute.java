class Solution {
    public String removeOuterParentheses(String s) {
        StringBuilder ans = new StringBuilder();

        int balance = 0, start = 0;   // Step 1: balance aur current part ka start
        for (int i = 0; i < s.length(); i++) {
            balance += (s.charAt(i) == '(') ? 1 : -1;   // '(' → +1, ')' → -1

            if (balance == 0) {                // Step 2: balance 0 → s[start..i] ek part
                ans.append(s, start + 1, i);   // bahar wala pair chhod ke andar ka rakho
                start = i + 1;                 // agla part yahan se
            }
        }

        return ans.toString();
    }
}
