class Solution {
    public String longestCommonPrefix(String[] strs) {
        String prefix = strs[0];   // Step 1: pehli string = prefix

        for (int i = 1; i < strs.length; i++) {     // Step 2: har string ke saath
            while (!strs[i].startsWith(prefix)) {   // fit nahi hota → last char hatao
                prefix = prefix.substring(0, prefix.length() - 1);
            }
        }

        return prefix;   // Step 3
    }
}
