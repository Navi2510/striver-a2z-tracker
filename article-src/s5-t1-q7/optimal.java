class Solution {
    public boolean isAnagram(String s, String t) {
        if (s.length() != t.length()) return false;   // Step 1: length alag → false
        int[] freq = new int[26];                     // 26 letters ka count
        for (int i = 0; i < s.length(); i++) {
            freq[s.charAt(i) - 'a']++;   // Step 2: s ka letter +1
            freq[t.charAt(i) - 'a']--;   // t ka letter -1
        }

        for (int f : freq)

            if (f != 0) return false;   // Step 3: koi count 0 nahi → anagram nahi
        return true;
    }
}
