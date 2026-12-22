class Solution {
    public int beautySum(String s) {
        int n = s.length(), sum = 0;
        for (int i = 0; i < n; i++) {   // Step 1: har start i
            int[] freq = new int[26];   // is start ke counts
            for (int j = i; j < n; j++) {
                freq[s.charAt(j) - 'a']++;   // Step 2: j ka ek char jodo (fresh nahi)
                int mx = 0, mn = Integer.MAX_VALUE;
                for (int f : freq) if (f > 0) { mx = Math.max(mx, f); mn = Math.min(mn, f); }   // max aur min count
                sum += mx - mn;   // beauty jodo
            }
        }
        return sum;
    }
}
