class Solution {
    public long countSubstr(String s, int k) {
        int n = s.length();
        long count = 0;
        for (int i = 0; i < n; i++) {
            int[] freq = new int[26];
            int distinct = 0;
            for (int j = i; j < n; j++) {             // grow substring s[i..j]
                if (freq[s.charAt(j) - 'a']++ == 0) distinct++;
                if (distinct == k) count++;
                else if (distinct > k) break;         // only grows from here
            }
        }
        return count;
    }
}
