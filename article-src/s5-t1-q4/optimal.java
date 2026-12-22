class Solution {
    public String longestCommonPrefix(String[] strs) {
        String first = strs[0];
        for (int col = 0; col < first.length(); col++) {   // Step 1: column by column
            char c = first.charAt(col);   // pehli string ka is column ka char
            for (int i = 1; i < strs.length; i++) {
                if (col >= strs[i].length() || strs[i].charAt(col) != c) {   // Step 2: koi string chhoti ya char alag → yahin tak
                    return first.substring(0, col);
                }
            }
        }
        return first;   // sab match
    }
}
