class Solution {
    public int maxDepth(String s) {
        int depth = 0, ans = 0;
        for (char c : s.toCharArray()) {
            if (c == '(') ans = Math.max(ans, ++depth);   // one more open bracket
            else if (c == ')') depth--;
        }
        return ans;
    }
}
