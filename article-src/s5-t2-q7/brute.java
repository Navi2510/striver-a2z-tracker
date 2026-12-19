class Solution {
    public int beautySum(String s) {
        int n = s.length(), sum = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                int[] freq = new int[26];
                for (int k = i; k <= j; k++) freq[s.charAt(k) - 'a']++;   // recount s[i..j]
                int mx = 0, mn = Integer.MAX_VALUE;
                for (int f : freq) if (f > 0) { mx = Math.max(mx, f); mn = Math.min(mn, f); }
                sum += mx - mn;
            }
        }
        return sum;
    }
}
