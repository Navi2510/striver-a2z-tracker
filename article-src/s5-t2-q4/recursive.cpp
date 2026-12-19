class Solution {
    // reads digits from index i onward, num = value so far; returns the clamped result
    long long helper(const string& s, int i, long long num, int sign) {
        if (i >= (int) s.size() || !isdigit(s[i])) return sign * num;   // base case
        num = num * 10 + (s[i] - '0');
        if (sign * num >= INT_MAX) return INT_MAX;
        if (sign * num <= INT_MIN) return INT_MIN;
        return helper(s, i + 1, num, sign);
    }
public:
    int myAtoi(string s) {
        int i = 0, n = s.size(), sign = 1;
        while (i < n && s[i] == ' ') i++;
        if (i < n && (s[i] == '+' || s[i] == '-')) {
            if (s[i] == '-') sign = -1;
            i++;
        }
        return (int) helper(s, i, 0, sign);
    }
};
