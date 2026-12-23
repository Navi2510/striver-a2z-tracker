class Solution {
    public String intToRoman(int num) {
        // bade se chhote values (900, 400... bhi)
        int[] values = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
        String[] syms = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};
        StringBuilder ans = new StringBuilder();

        for (int i = 0; i < values.length; i++) {   // Step 1: har value bade se chhote

            while (num >= values[i]) {   // Step 2: jab tak fit ho, symbol lo
                ans.append(syms[i]);
                num -= values[i];   // utna ghatao: 1994 → 994
            }
        }

        return ans.toString();
    }
}
