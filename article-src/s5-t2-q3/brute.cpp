class Solution {
    int val(char c) {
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

    void rep(string& s, const string& a, const string& b) {
        size_t p;
        while ((p = s.find(a)) != string::npos) s.replace(p, a.size(), b);
    }

public:
    int romanToInt(string s) {
        rep(s, "IV", "IIII");   // Step 1: subtractive pairs ko addition me (IV → IIII)
        rep(s, "IX", "VIIII");
        rep(s, "XL", "XXXX");
        rep(s, "XC", "LXXXX");
        rep(s, "CD", "CCCC");
        rep(s, "CM", "DCCCC");
        int sum = 0;

        for (char c : s) sum += val(c);   // Step 2: sab jodo
        return sum;
    }
};
