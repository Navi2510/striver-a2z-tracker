class Solution {
public:
    int countDigits(int n) {
        return (int)(log10(n) + 1);   // floor(log10(7789)) = 3, +1 = 4 digits
    }
};
