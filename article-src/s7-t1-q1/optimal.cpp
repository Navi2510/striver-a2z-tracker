class Solution {
public:
    long long helper(const string& s, int i, long long num, int sign) {
        if (i == (int)s.size() || !isdigit(s[i])) return sign * num;   // base case: digit khatam → result
        num = num * 10 + (s[i] - '0');                                 // ek digit jodo
        if (sign * num > INT_MAX) return INT_MAX;                      // overflow → jaldi stop
        if (sign * num < INT_MIN) return INT_MIN;
        return helper(s, i + 1, num, sign);   // agla digit agli call
    }

    int myAtoi(string s) {
        int i = 0, n = s.size();

        while (i < n && s[i] == ' ') i++;   // Step 1: aage ke spaces skip
        int sign = 1;

        if (i < n && (s[i] == '+' || s[i] == '-')) {   // Step 2: optional sign
            sign = s[i] == '-' ? -1 : 1;               // "-" → -1
            i++;
        }

        return (int)helper(s, i, 0, sign);   // Step 3: digits recursion se
    }
};
