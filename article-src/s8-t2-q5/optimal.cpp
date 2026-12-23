class Solution {
public:
    vector<int> twoOddNum(vector<int>& arr) {
        int xr = 0;

        for (int x : arr) xr ^= x;   // Step 1: sab XOR → xr = a^b (5^1 = 100)

        int rightmost = xr & -xr;   // Step 2: sabse neeche ka bit jahan a, b alag
        int b1 = 0, b2 = 0;
        for (int x : arr) {
            if (x & rightmost)

                b1 ^= x;   // Step 3: us bit se do group, har group XOR
            else
                b2 ^= x;
        }

        return {max(b1, b2), min(b1, b2)};   // bada pehle
    }
};
