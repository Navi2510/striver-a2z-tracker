class Solution {
    public String largestOddNumber(String num) {
        for (int i = num.length() - 1; i >= 0; i--) {   // Step 1: right se pehla odd digit dhoondo
            if ((num.charAt(i) - '0') % 2 == 1) {       // odd digit mila

                return num.substring(0, i + 1);   // Step 2: 0..i sabse lamba odd prefix
            }
        }

        return "";   // koi odd digit nahi
    }
}
