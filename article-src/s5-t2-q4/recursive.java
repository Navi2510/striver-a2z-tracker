class Solution {
    // reads digits from index i onward, num = value so far; returns the clamped result
    private long helper(String s, int i, long num, int sign) {
        if (i >= s.length() || !Character.isDigit(s.charAt(i))) return sign * num;   // base case
        num = num * 10 + (s.charAt(i) - '0');
        if (sign * num >= Integer.MAX_VALUE) return Integer.MAX_VALUE;
        if (sign * num <= Integer.MIN_VALUE) return Integer.MIN_VALUE;
        return helper(s, i + 1, num, sign);
    }

    public int myAtoi(String s) {
        int i = 0, n = s.length(), sign = 1;
        while (i < n && s.charAt(i) == ' ') i++;
        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {
            if (s.charAt(i) == '-') sign = -1;
            i++;
        }
        return (int) helper(s, i, 0, sign);
    }
}
