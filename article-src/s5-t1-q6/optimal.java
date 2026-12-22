class Solution {
    public boolean rotateString(String s, String goal) {
        return s.length() == goal.length() && (s + s).contains(goal);   // s+s me har rotation hai: "abcdeabcde" me "cdeab"
    }
}
