class Solution {
public:
    bool isPalindrome(int x) {
        if (x < 0) return false;   // Step 1: negative kabhi palindrome nahi
        long long rev = 0;
        int dup = x;   // original ki copy, x baad me compare ke liye chahiye

        // Step 2: poora number reverse karo
        while (dup > 0) {
            rev = rev * 10 + dup % 10;   // last digit rev ke end me: 121 → 1 → 12 → 121
            dup = dup / 10;
        }

        return rev == x;   // Step 3: ulta == original?
    }
};
