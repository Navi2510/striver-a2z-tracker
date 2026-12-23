class Solution {
    public long countSubstr(String s, int k) {
        int n = s.length();
        long count = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int[] freq = new int[26];
            int distinct = 0;
            for (int j = i; j < n; j++) {
                if (freq[s.charAt(j) - 'a']++ == 0) distinct++;   // Step 2: naya char → distinct+1
                if (distinct == k)
                    count++;   // exactly k → count
                else if (distinct > k)
                    break;   // k se zyada → aage aur badhega, stop
            }
        }

        return count;
    }
}
