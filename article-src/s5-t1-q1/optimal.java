class Solution {
    public String removeOuterParentheses(String s) {
        StringBuilder ans = new StringBuilder();

        int depth = 0;   // Step 1: abhi kitne andar hain
        for (char c : s.toCharArray()) {
            if (c == '(') {                     // Step 2: '(' aaya
                if (depth > 0) ans.append(c);   // depth 0 tha → outermost, skip; warna rakho
                depth++;
            } else {
                depth--;                        // Step 3: ")" → pehle depth kam
                if (depth > 0) ans.append(c);   // ab 0 → outermost closing, skip
            }
        }

        return ans.toString();
    }
}
