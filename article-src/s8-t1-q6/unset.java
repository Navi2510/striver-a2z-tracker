import java.util.*;

class Solution {
    public int unsetRightmostSetBit(int n) {
        return n & (n - 1);                        // n-1 flips the lowest 1 and the 0s after it
    }
}
