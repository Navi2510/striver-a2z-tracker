class Solution {
    public boolean isPalindrome(int x) {
        // negatives, and numbers ending in 0 (except 0 itself), are never palindromes
        if (x < 0 || (x % 10 == 0 && x != 0)) return false;
        int rev = 0;
        while (x > rev) {                              // stop at the middle
            rev = rev * 10 + x % 10;
            x = x / 10;
        }
        return x == rev || x == rev / 10;              // even length / odd length
    }
}
