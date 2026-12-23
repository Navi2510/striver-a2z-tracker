class Solution {
    private int val(char c) {
        switch (c) {
            case 'I':
                return 1;
            case 'V':
                return 5;
            case 'X':
                return 10;
            case 'L':
                return 50;
            case 'C':
                return 100;
            case 'D':
                return 500;
            default:
                return 1000;
        }
    }

    public int romanToInt(String s) {
        int sum = 0;

        for (int i = 0; i < s.length(); i++) {   // Step 1: har symbol
            int cur = val(s.charAt(i));          // is symbol ki value

            // Step 2: agla bada → chhota pehle → minus (IV = 4)
            if (i + 1 < s.length() && cur < val(s.charAt(i + 1)))
                sum -= cur;
            else
                sum += cur;   // warna add
        }

        return sum;
    }
}
