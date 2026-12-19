class Solution {
public:
    int myAtoi(string s) {
        int i = 0, n = s.size(), sign = 1;
        while (i < n && s[i] == ' ') i++;             // 1. skip leading spaces
        if (i < n && (s[i] == '+' || s[i] == '-')) {  // 2. optional sign
            if (s[i] == '-') sign = -1;
            i++;
        }
        long long num = 0;
        while (i < n && isdigit(s[i])) {              // 3. read digits
            num = num * 10 + (s[i] - '0');
            if (sign * num >= INT_MAX) return INT_MAX;   // 4. clamp early
            if (sign * num <= INT_MIN) return INT_MIN;
            i++;
        }
        return (int) (sign * num);
    }
};
