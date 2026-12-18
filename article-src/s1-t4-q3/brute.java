class Solution {
    public boolean isPalindrome(int x) {
        if (x < 0) return false;                       // '-' can't match at the end
        long rev = 0;                                  // long: reversed value may exceed int
        int dup = x;
        while (dup > 0) {
            rev = rev * 10 + dup % 10;
            dup = dup / 10;
        }
        return rev == x;
    }
}
