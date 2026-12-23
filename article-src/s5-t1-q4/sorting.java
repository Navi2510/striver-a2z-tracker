import java.util.*;

class Solution {
    public String longestCommonPrefix(String[] strs) {
        String[] a = strs.clone();

        Arrays.sort(a);                                // Step 1: sort
        String first = a[0], last = a[a.length - 1];   // pehli aur last sabse alag
        int i = 0;

        // Step 2: dono ka common hissa
        while (i < first.length() && i < last.length() && first.charAt(i) == last.charAt(i)) i++;
        return first.substring(0, i);   // yahi sabka common
    }
}
