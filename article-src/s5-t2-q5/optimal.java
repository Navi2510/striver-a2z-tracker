class Solution {
    private long atMost(String s, int k) {
        if (k < 0) return 0;   // atMost(-1) = 0
        int[] freq = new int[26];
        int left = 0, distinct = 0;
        long count = 0;
        for (int right = 0; right < s.length(); right++) {
            if (freq[s.charAt(right) - 'a']++ == 0) distinct++;   // right ka char add, naya ho to distinct+1
            while (distinct > k) {                                // zyada distinct → left se hatao
                if (--freq[s.charAt(left) - 'a'] == 0) distinct--;
                left++;
            }

            count += right - left + 1;   // right pe khatam hone wale saare valid substrings
        }

        return count;
    }

    public long countSubstr(String s, int k) {
        return atMost(s, k) - atMost(s, k - 1);   // exactly k = atMost(k) - atMost(k-1)
    }
}
