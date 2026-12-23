class Solution {
    long long helper(const string& s, int i, long long num, int sign) {
        if (i >= (int)s.size() || !isdigit(s[i])) return sign * num;   // base case: end ya non-digit → result
        num = num * 10 + (s[i] - '0');                                 // ek digit jodo
        if (sign * num >= INT_MAX) return INT_MAX;                     // limit cross → clamp
        if (sign * num <= INT_MIN) return INT_MIN;
        return helper(s, i + 1, num, sign);   // agla digit agli call me
    }

public:
    int myAtoi(string s) {
        int i = 0, n = s.size(), sign = 1;

        while (i < n && s[i] == ' ') i++;   // Step 1: aage ke spaces skip

        if (i < n && (s[i] == '+' || s[i] == '-')) {   // Step 2: optional sign
            if (s[i] == '-') sign = -1;                // "-" → negative
            i++;
        }

        return (int)helper(s, i, 0, sign);   // Step 3: digits recursion se
    }
};
