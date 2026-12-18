class Solution {
public:
    int missingNumber(vector<int>& a, int N) {
        int xor1 = 0, xor2 = 0;
        for (int i = 0; i < N - 1; i++) {
            xor2 ^= a[i];                 // XOR of the array
            xor1 ^= (i + 1);              // XOR of 1 .. N-1
        }
        xor1 ^= N;                        // now XOR of 1 .. N
        return xor1 ^ xor2;               // pairs cancel, missing one stays
    }
};
