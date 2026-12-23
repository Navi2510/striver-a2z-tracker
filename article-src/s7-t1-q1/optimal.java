import java.util.*;

class Solution {
    private long helper(String s, int i, long num, int sign) {
        // base case: digit khatam → result
        if (i == s.length() || !Character.isDigit(s.charAt(i))) return sign * num;
        num = num * 10 + (s.charAt(i) - '0');                           // ek digit jodo
        if (sign * num > Integer.MAX_VALUE) return Integer.MAX_VALUE;   // overflow → jaldi stop
        if (sign * num < Integer.MIN_VALUE) return Integer.MIN_VALUE;
        return helper(s, i + 1, num, sign);   // agla digit agli call
    }

    public int myAtoi(String s) {
        int i = 0, n = s.length();

        while (i < n && s.charAt(i) == ' ') i++;   // Step 1: aage ke spaces skip
        int sign = 1;

        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {   // Step 2: optional sign
            sign = s.charAt(i) == '-' ? -1 : 1;                      // "-" → -1
            i++;
        }

        return (int) helper(s, i, 0, sign);   // Step 3: digits recursion se
    }
}
