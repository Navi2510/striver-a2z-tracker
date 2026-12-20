class Solution {
public:
    // xor of 1..n follows a cycle of 4
    int xorTill(int n) {
        if (n % 4 == 0) return n;
        if (n % 4 == 1) return 1;
        if (n % 4 == 2) return n + 1;
        return 0;
    }
    int findXOR(int l, int r) {
        return xorTill(r) ^ xorTill(l - 1);        // 1..l-1 cancels out
    }
};
