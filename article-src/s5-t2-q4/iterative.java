class Solution {
    public int myAtoi(String s) {
        int i = 0, n = s.length(), sign = 1;

        while (i < n && s.charAt(i) == ' ') i++;   // Step 1: aage ke spaces skip

        if (i < n && (s.charAt(i) == '+' || s.charAt(i) == '-')) {   // Step 2: optional sign
            if (s.charAt(i) == '-') sign = -1;                       // "-" → negative
            i++;
        }

        long num = 0;

        while (i < n && Character.isDigit(s.charAt(i))) {   // Step 3: digits padho
            num = num * 10 + (s.charAt(i) - '0');           // 42 = 4*10 + 2

            // Step 4: limit cross → clamp (har digit ke baad)
            if (sign * num >= Integer.MAX_VALUE) return Integer.MAX_VALUE;
            if (sign * num <= Integer.MIN_VALUE) return Integer.MIN_VALUE;
            i++;
        }

        return (int) (sign * num);   // Step 5: sign lagao
    }
}
