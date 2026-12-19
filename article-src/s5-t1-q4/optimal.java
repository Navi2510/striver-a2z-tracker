class Solution {
    public String longestCommonPrefix(String[] strs) {
        String first = strs[0];
        for (int col = 0; col < first.length(); col++) {
            char c = first.charAt(col);
            for (int i = 1; i < strs.length; i++) {
                if (col >= strs[i].length() || strs[i].charAt(col) != c) {
                    return first.substring(0, col);   // column col breaks the match
                }
            }
        }
        return first;
    }
}
