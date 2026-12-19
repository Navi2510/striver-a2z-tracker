class Solution {
    // is a bigger than b as numbers? (both without leading zeros)
    private boolean bigger(String a, String b) {
        if (a.length() != b.length()) return a.length() > b.length();
        return a.compareTo(b) > 0;
    }

    public String largestOddNumber(String num) {
        String best = "";
        int n = num.length();
        for (int i = 0; i < n; i++) {
            for (int j = i; j < n; j++) {
                if ((num.charAt(j) - '0') % 2 == 1) {        // substring num[i..j] is odd
                    String cur = num.substring(i, j + 1);
                    if (best.isEmpty() || bigger(cur, best)) best = cur;
                }
            }
        }
        return best;
    }
}
