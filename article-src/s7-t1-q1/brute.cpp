class Solution {
public:
    int myAtoi(string s) {
        int i = 0, n = s.size();

        while (i < n && s[i] == ' ') i++;   // Step 1: aage ke spaces skip
        int sign = 1;

        if (i < n && (s[i] == '+' || s[i] == '-')) {   // Step 2: optional sign
            sign = s[i] == '-' ? -1 : 1;               // "-" → -1
            i++;
        }

        long long num = 0;

        while (i < n && isdigit(s[i])) {                // Step 3: digits padho
            num = num * 10 + (s[i] - '0');              // digit end me jodo: 4 → 42
            if (sign * num > INT_MAX) return INT_MAX;   // range ke bahar → clamp
            if (sign * num < INT_MIN) return INT_MIN;
            i++;
        }

        return (int)(sign * num);   // Step 4: sign lagao
    }
};
