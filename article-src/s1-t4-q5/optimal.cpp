class Solution {
public:
    bool isArmstrong(int n) {
        int k = to_string(n).size();                   // number of digits
        int sum = 0, dup = n;
        while (dup > 0) {
            int d = dup % 10;
            int p = 1;
            for (int t = 0; t < k; t++) p *= d;        // d^k without floating point
            sum += p;
            dup = dup / 10;
        }
        return sum == n;
    }
};
