class Solution {
    public int beautySum(String s) {
        int n = s.length(), sum = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har substring (i, j)
            for (int j = i; j < n; j++) {
                int[] freq = new int[26];

                // Step 2: s[i..j] fresh gino
                for (int k = i; k <= j; k++) freq[s.charAt(k) - 'a']++;
                int mx = 0, mn = Integer.MAX_VALUE;

                for (int f : freq)

                    if (f > 0) {   // Step 3: jo letters hain unka max aur min
                        mx = Math.max(mx, f);
                        mn = Math.min(mn, f);
                    }

                sum += mx - mn;   // beauty jodo
            }
        }

        return sum;
    }
}
