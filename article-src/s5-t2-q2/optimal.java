class Solution {
    public int maxDepth(String s) {
        int depth = 0, ans = 0;
        for (char c : s.toCharArray()) {
            if (c == '(')

                ans = Math.max(ans, ++depth);   // Step 1: "(" → depth+1 aur max update
            else if (c == ')')
                depth--;   // ")" → depth-1
        }

        return ans;
    }
}
