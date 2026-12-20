import java.util.*;

class Solution {
    // reads digits from index i onwards; num = value built so far
    private long helper(String s, int i, long num, int sign) {
        if (i == s.length() || !Character.isDigit(s.charAt(i))) return sign * num;   // no more digits
        num = num * 10 + (s.charAt(i) - '0');
        if (sign * num > Integer.MAX_VALUE) return Integer.MAX_VALUE;   // stop early on overflow
        if (sign * num < Integer.MIN_VALUE) return Integer.MIN_VALUE;
        return helper(s, i + 1, num, sign);                   // next digit
    }
    public int myAtoi(String s) {
        int i = 0, n = s.length();
        while (i < n && s.charAt(i) == ' ') i++;
        int sign = 1;
        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {
            sign = s.charAt(i) == '-' ? -1 : 1;
            i++;
        }
        return (int) helper(s, i, 0, sign);
    }
}
