class Solution {
public:
    int countDigits(int n) {
        int cnt = 0;
        while (n > 0) {
            cnt++;                        // one digit consumed
            n = n / 10;                   // drop the last digit
        }
        return cnt;
    }
};
