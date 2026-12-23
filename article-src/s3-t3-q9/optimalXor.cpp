class Solution {
public:
    vector<int> findMissingRepeatingNumbers(vector<int>& a) {
        int n = a.size(), xr = 0;
        for (int i = 0; i < n; i++) {
            xr ^= a[i];

            xr ^= (i + 1);   // Step 1: values aur 1..n XOR → end me X ^ Y
        }

        int bit = xr & -xr;   // sabse right set bit: yahan X aur Y alag
        int one = 0, zero = 0;
        for (int i = 0; i < n; i++) {
            if (a[i] & bit)
                one ^= a[i];
            else

                zero ^= a[i];   // Step 2: us bit se do group, har group XOR
            if ((i + 1) & bit)
                one ^= (i + 1);
            else
                zero ^= (i + 1);   // 1..n ko bhi group me
        }

        int cnt = 0;

        for (int v : a)

            if (v == zero) cnt++;   // Step 3: gin ke dekho kaun repeat hai
        if (cnt == 2) return {zero, one};
        return {one, zero};
    }
};
