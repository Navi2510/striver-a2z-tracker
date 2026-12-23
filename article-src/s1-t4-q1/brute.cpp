class Solution {
public:
    int countDigits(int n) {
        // Step 1: digits ka counter
        int cnt = 0;

        while (n > 0) {   // Step 2: jab tak number bacha hai
            cnt++;        // ek digit count kiya
            n = n / 10;   // last digit hata diya: 7789 → 778
        }

        return cnt;   // Step 3: total digits
    }
};
