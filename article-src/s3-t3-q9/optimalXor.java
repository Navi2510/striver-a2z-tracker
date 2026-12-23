class Solution {
    public int[] findMissingRepeatingNumbers(int[] a) {
        int n = a.length, xr = 0;
        for (int i = 0; i < n; i++) {
            xr ^= a[i];

            xr ^= (i + 1);   // Step 1: values aur 1..n XOR → end me X ^ Y
        }

        int bit = xr & -xr;   // sabse right set bit: yahan X aur Y alag
        int one = 0, zero = 0;
        for (int i = 0; i < n; i++) {
            if ((a[i] & bit) != 0)
                one ^= a[i];
            else

                zero ^= a[i];   // Step 2: us bit se do group, har group XOR
            // 1..n ko bhi group me
            if (((i + 1) & bit) != 0)
                one ^= (i + 1);
            else
                zero ^= (i + 1);
        }

        int cnt = 0;

        for (int v : a)

            if (v == zero) cnt++;   // Step 3: gin ke dekho kaun repeat hai
        if (cnt == 2) return new int[] {zero, one};
        return new int[] {one, zero};
    }
}
