class Solution {
public:
    int myAtoi(string s) {
        int i = 0, n = s.size();
        while (i < n && s[i] == ' ') i++;                     // skip leading spaces
        int sign = 1;
        if (i < n && (s[i] == '+' || s[i] == '-')) {
            sign = s[i] == '-' ? -1 : 1;
            i++;
        }
        long long num = 0;
        while (i < n && isdigit(s[i])) {
            num = num * 10 + (s[i] - '0');                    // append the digit
            if (sign * num > INT_MAX) return INT_MAX;         // clamp
            if (sign * num < INT_MIN) return INT_MIN;
            i++;
        }
        return (int)(sign * num);
    }
};
