class Solution {
    public int reverse(int x) {
        int rev = 0;

        // Step 1: jab tak digits bache
        while (x != 0) {
            int digit = x % 10;   // last digit: 123 → 3
            x = x / 10;           // last digit hataya: 123 → 12

            // Step 2: rev*10 + digit se pehle overflow check
            if (rev > Integer.MAX_VALUE / 10 || (rev == Integer.MAX_VALUE / 10 && digit > 7)) return 0;
            if (rev < Integer.MIN_VALUE / 10 || (rev == Integer.MIN_VALUE / 10 && digit < -8)) return 0;

            rev = rev * 10 + digit;   // Step 3: digit ko end me jodo: 3 → 32 → 321
        }

        return rev;
    }
}
