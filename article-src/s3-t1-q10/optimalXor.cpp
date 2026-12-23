class Solution {
public:
    int missingNumber(vector<int>& a, int N) {
        int xor1 = 0, xor2 = 0;

        for (int i = 0; i < N - 1; i++) {   // Step 1: ek loop me dono XOR
            xor2 ^= a[i];                   // array ka XOR
            xor1 ^= (i + 1);                // 1..N-1 ka XOR
        }

        xor1 ^= N;   // ab 1..N ka XOR

        return xor1 ^ xor2;   // Step 2: pairs cancel, missing bacha
    }
};
