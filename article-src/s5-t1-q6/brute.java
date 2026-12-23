class Solution {
    public boolean rotateString(String s, String goal) {
        if (s.length() != goal.length()) return false;   // Step 1: length alag → kabhi nahi
        int n = s.length();

        for (int k = 0; k < n; k++) {                              // Step 2: har rotation k
            String rotated = s.substring(k) + s.substring(0, k);   // pehle k chars end me: abcde → cdeab (k=2)
            if (rotated.equals(goal)) return true;                 //  goal mila → true
        }

        return n == 0;
    }
}
