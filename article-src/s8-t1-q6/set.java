import java.util.*;

class Solution {
    public int setRightmostUnsetBit(int n) {
        return n | (n + 1);                        // n+1 flips the lowest 0 and the 1s after it
    }
}
