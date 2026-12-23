class Solution {
public:
    string intToRoman(int num) {
        // bade se chhote values (900, 400... bhi)
        int values[] = {1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1};
        string syms[] = {"M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"};
        string ans;

        for (int i = 0; i < 13; i++) {   // Step 1: har value bade se chhote

            while (num >= values[i]) {   // Step 2: jab tak fit ho, symbol lo
                ans += syms[i];
                num -= values[i];   // utna ghatao: 1994 → 994
            }
        }

        return ans;
    }
};
