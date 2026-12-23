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
        s = s.replace("IV", "IIII").replace("IX", "VIIII")   // Step 1: subtractive pairs ko addition me (IV → IIII)
                    .replace("XL", "XXXX")
                    .replace("XC", "LXXXX")
                    .replace("CD", "CCCC")
                    .replace("CM", "DCCCC");
        int sum = 0;

        for (char c : s.toCharArray()) sum += val(c);   // Step 2: sab jodo
        return sum;
    }
}
