class Solution {
    private boolean bigger(String a, String b) {
        if (a.length() != b.length()) return a.length() > b.length();   // lamba = bada
        return a.compareTo(b) > 0;
    }

    public String largestOddNumber(String num) {
        String best = "";
        int n = num.length();

        for (int i = 0; i < n; i++) {   // Step 1: har substring num[i..j]
            for (int j = i; j < n; j++) {
                if ((num.charAt(j) - '0') % 2 == 1) {   // last digit odd → odd number
                    String cur = num.substring(i, j + 1);

                    // Step 2: bada mila → best
                    if (best.isEmpty() || bigger(cur, best)) best = cur;
                }
            }
        }

        return best;
    }
}
