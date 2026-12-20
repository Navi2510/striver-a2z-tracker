import java.util.*;

class Solution {
    public int[] twoOddNum(int[] arr) {
        int xr = 0;
        for (int x : arr) xr ^= x;                 // xr = a ^ b (everything else cancels)
        int rightmost = xr & -xr;                  // a lowest bit where a and b differ
        int b1 = 0, b2 = 0;
        for (int x : arr) {
            if ((x & rightmost) != 0) b1 ^= x;     // group with that bit set
            else b2 ^= x;                          // group with that bit clear
        }
        return new int[]{Math.max(b1, b2), Math.min(b1, b2)};
    }
}
