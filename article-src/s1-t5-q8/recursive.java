class Solution {
    private boolean check(String s, int i) {
        int n = s.length();
        if (i >= n / 2) return true;                  // all pairs matched
        if (s.charAt(i) != s.charAt(n - i - 1)) return false;
        return check(s, i + 1);                       // check the inner part
    }

    public boolean isPalindrome(String s) {
        StringBuilder sb = new StringBuilder();
        for (char c : s.toCharArray()) {
            if (Character.isLetterOrDigit(c)) sb.append(Character.toLowerCase(c));
        }
        return check(sb.toString(), 0);
    }
}
