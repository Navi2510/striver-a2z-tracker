class Solution {
    private boolean check(String s, int i) {
        int n = s.length();

        if (i >= n / 2) return true;                            // Step 3a: base case: saare pairs match
        if (s.charAt(i) != s.charAt(n - i - 1)) return false;   // i aur uska mirror alag → false
        return check(s, i + 1);                                 // andar wala part check
    }

    public boolean isPalindrome(String s) {
        StringBuilder sb = new StringBuilder();

        // Step 1: sirf letters/digits lowercase me rakho
        for (char c : s.toCharArray()) {
            if (Character.isLetterOrDigit(c)) sb.append(Character.toLowerCase(c));
        }

        return check(sb.toString(), 0);   // Step 2: index 0 se compare shuru
    }
}
