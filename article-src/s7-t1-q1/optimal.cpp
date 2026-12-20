class Solution {
public:
    // reads digits from index i onwards; num = value built so far
    long long helper(const string& s, int i, long long num, int sign) {
        if (i == (int)s.size() || !isdigit(s[i])) return sign * num;   // no more digits
        num = num * 10 + (s[i] - '0');
        if (sign * num > INT_MAX) return INT_MAX;             // stop early on overflow
        if (sign * num < INT_MIN) return INT_MIN;
        return helper(s, i + 1, num, sign);                   // next digit
    }
    int myAtoi(string s) {
        int i = 0, n = s.size();
        while (i < n && s[i] == ' ') i++;
        int sign = 1;
        if (i < n && (s[i] == '+' || s[i] == '-')) {
            sign = s[i] == '-' ? -1 : 1;
            i++;
        }
        return (int)helper(s, i, 0, sign);
    }
};
