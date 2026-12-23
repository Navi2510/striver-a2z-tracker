class Solution {
public:
    int myAtoi(string s) {
        int i = 0, n = s.size(), sign = 1;

        while (i < n && s[i] == ' ') i++;   // Step 1: aage ke spaces skip

        if (i < n && (s[i] == '+' || s[i] == '-')) {   // Step 2: optional sign
            if (s[i] == '-') sign = -1;                // "-" → negative
            i++;
        }

        long long num = 0;

        while (i < n && isdigit(s[i])) {     // Step 3: digits padho
            num = num * 10 + (s[i] - '0');   // 42 = 4*10 + 2

            if (sign * num >= INT_MAX) return INT_MAX;   // Step 4: limit cross → clamp (har digit ke baad)
            if (sign * num <= INT_MIN) return INT_MIN;
            i++;
        }

        return (int)(sign * num);   // Step 5: sign lagao
    }
};
