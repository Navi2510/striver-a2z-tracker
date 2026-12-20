class Solution {
public:
    bool isOdd(int n) {
        return (n & 1) == 1;                       // last bit 1 -> odd
    }
};
