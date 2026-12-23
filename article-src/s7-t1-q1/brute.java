import java.util.*;

class Solution {
    public int myAtoi(String s) {
        int i = 0, n = s.length();

        while (i < n && s.charAt(i) == ' ') i++;   // Step 1: aage ke spaces skip
        int sign = 1;

        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {   // Step 2: optional sign
            sign = s.charAt(i) == '-' ? -1 : 1;                      // "-" → -1
            i++;
        }

        long num = 0;

        while (i < n && Character.isDigit(s.charAt(i))) {   // Step 3: digits padho
            num = num * 10 + (s.charAt(i) - '0');           // digit end me jodo: 4 → 42
            // range ke bahar → clamp
            if (sign * num > Integer.MAX_VALUE) return Integer.MAX_VALUE;
            if (sign * num < Integer.MIN_VALUE) return Integer.MIN_VALUE;
            i++;
        }

        return (int) (sign * num);   // Step 4: sign lagao
    }
}
