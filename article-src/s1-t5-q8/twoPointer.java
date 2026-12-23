class Solution {
    public boolean isPalindrome(String s) {
        int l = 0, r = s.length() - 1;   // Step 1: l start pe, r end pe

        while (l < r) {   // Step 2: jab tak mile nahi
            // l pe space/comma → skip
            while (l < r && !Character.isLetterOrDigit(s.charAt(l))) l++;
            // r pe junk → skip
            while (l < r && !Character.isLetterOrDigit(s.charAt(r))) r--;
            // lowercase me alag → palindrome nahi
            if (Character.toLowerCase(s.charAt(l)) != Character.toLowerCase(s.charAt(r))) return false;
            l++;   // dono andar ki taraf
            r--;
        }

        return true;   // Step 3: sab match
    }
}
