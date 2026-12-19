class Solution {
    public int beautySum(String s) {
        int n = s.length(), sum = 0;
        for (int i = 0; i < n; i++) {
            int[] freq = new int[26];                 // counts of s[i..j], extended one char at a time
            for (int j = i; j < n; j++) {
                freq[s.charAt(j) - 'a']++;
                int mx = 0, mn = Integer.MAX_VALUE;
                for (int f : freq) if (f > 0) { mx = Math.max(mx, f); mn = Math.min(mn, f); }
                sum += mx - mn;
            }
        }
        return sum;
    }
}
