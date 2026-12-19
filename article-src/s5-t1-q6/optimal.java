class Solution {
    public boolean rotateString(String s, String goal) {
        // every rotation of s is a substring of s + s
        return s.length() == goal.length() && (s + s).contains(goal);
    }
}
