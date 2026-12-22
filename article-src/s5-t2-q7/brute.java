class Solution {
    public int beautySum(String s) {
        int n = s.length(), sum = 0;
        for (int i = 0; i < n; i++) {   // Step 1: har substring (i, j)
            for (int j = i; j < n; j++) {
                int[] freq = new int[26];
                for (int k = i; k <= j; k++) freq[s.charAt(k) - 'a']++;   // Step 2: s[i..j] fresh gino
                int mx = 0, mn = Integer.MAX_VALUE;
                for (int f : freq) if (f > 0) { mx = Math.max(mx, f); mn = Math.min(mn, f); }   // Step 3: jo letters hain unka max aur min
                sum += mx - mn;   // beauty jodo
            }
        }
        return sum;
    }
}
