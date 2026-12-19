class Solution {
    public int myAtoi(String s) {
        int i = 0, n = s.length(), sign = 1;
        while (i < n && s.charAt(i) == ' ') i++;      // 1. skip leading spaces
        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {   // 2. optional sign
            if (s.charAt(i) == '-') sign = -1;
            i++;
        }
        long num = 0;
        while (i < n && Character.isDigit(s.charAt(i))) {   // 3. read digits
            num = num * 10 + (s.charAt(i) - '0');
            if (sign * num >= Integer.MAX_VALUE) return Integer.MAX_VALUE;   // 4. clamp early
            if (sign * num <= Integer.MIN_VALUE) return Integer.MIN_VALUE;
            i++;
        }
        return (int) (sign * num);
    }
}
