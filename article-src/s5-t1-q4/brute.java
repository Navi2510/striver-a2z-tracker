class Solution {
    public String longestCommonPrefix(String[] strs) {
        String prefix = strs[0];
        for (int i = 1; i < strs.length; i++) {
            while (!strs[i].startsWith(prefix)) {     // shrink until it fits this string
                prefix = prefix.substring(0, prefix.length() - 1);
            }
        }
        return prefix;
    }
}
