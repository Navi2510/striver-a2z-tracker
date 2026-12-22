class Solution {
    public boolean isPalindrome(String s) {
        int l = 0, r = s.length() - 1;   // Step 1: l start pe, r end pe
        while (l < r) {   // Step 2: jab tak mile nahi
            while (l < r && !Character.isLetterOrDigit(s.charAt(l))) l++;   // l pe space/comma → skip
            while (l < r && !Character.isLetterOrDigit(s.charAt(r))) r--;   // r pe junk → skip
            if (Character.toLowerCase(s.charAt(l)) != Character.toLowerCase(s.charAt(r))) return false;   // lowercase me alag → palindrome nahi
            l++;   // dono andar ki taraf
            r--;
        }
        return true;   // Step 3: sab match
    }
}
