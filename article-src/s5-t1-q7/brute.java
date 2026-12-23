import java.util.*;

class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) return false;   // length alag → anagram nahi
        char[] a = s.toCharArray(), b = t.toCharArray();

        Arrays.sort(a);   // Step 1: dono sort
        Arrays.sort(b);

        return Arrays.equals(a, b);   // Step 2: sorted same → anagram
    }
}
