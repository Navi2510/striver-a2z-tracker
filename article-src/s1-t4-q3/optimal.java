class Solution {
    public boolean isPalindrome(int x) {
        if (x < 0 || (x % 10 == 0 && x != 0)) return false;   // Step 1: negative ya 0 pe khatam (10, 120) → false
        int rev = 0;

        while (x > rev) {              // Step 2: sirf aadhe tak reverse: 1221 → x=12, rev=12
            rev = rev * 10 + x % 10;   // x ka last digit rev me
            x = x / 10;
        }

        return x == rev || x == rev / 10;   // Step 3: even length: 12==12, odd: 123/10 = 12
    }
}
