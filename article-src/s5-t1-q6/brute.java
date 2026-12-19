class Solution {
    public boolean rotateString(String s, String goal) {
        if (s.length() != goal.length()) return false;
        int n = s.length();
        for (int k = 0; k < n; k++) {
            String rotated = s.substring(k) + s.substring(0, k);   // move first k chars to the end
            if (rotated.equals(goal)) return true;
        }
        return n == 0;
    }
}
