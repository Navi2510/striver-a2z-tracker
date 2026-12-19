class Solution {
    // substrings with at most k distinct characters
    private long atMost(String s, int k) {
        if (k < 0) return 0;
        int[] freq = new int[26];
        int left = 0, distinct = 0;
        long count = 0;
        for (int right = 0; right < s.length(); right++) {
            if (freq[s.charAt(right) - 'a']++ == 0) distinct++;
            while (distinct > k) {                    // shrink until valid again
                if (--freq[s.charAt(left) - 'a'] == 0) distinct--;
                left++;
            }
            count += right - left + 1;                // all substrings ending at right
        }
        return count;
    }

    public long countSubstr(String s, int k) {
        return atMost(s, k) - atMost(s, k - 1);       // exactly k = at most k - at most (k-1)
    }
}
