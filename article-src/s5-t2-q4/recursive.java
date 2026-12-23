class Solution {
    private long helper(String s, int i, long num, int sign) {
        // base case: end ya non-digit → result
        if (i >= s.length() || !Character.isDigit(s.charAt(i))) return sign * num;
        num = num * 10 + (s.charAt(i) - '0');                            // ek digit jodo
        if (sign * num >= Integer.MAX_VALUE) return Integer.MAX_VALUE;   // limit cross → clamp
        if (sign * num <= Integer.MIN_VALUE) return Integer.MIN_VALUE;
        return helper(s, i + 1, num, sign);   // agla digit agli call me
    }

    public int myAtoi(String s) {
        int i = 0, n = s.length(), sign = 1;

        while (i < n && s.charAt(i) == ' ') i++;   // Step 1: aage ke spaces skip

        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {   // Step 2: optional sign
            if (s.charAt(i) == '-') sign = -1;                       // "-" → negative
            i++;
        }

        return (int) helper(s, i, 0, sign);   // Step 3: digits recursion se
    }
}
