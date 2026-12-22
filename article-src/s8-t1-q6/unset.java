import java.util.*;

class Solution {
    public int unsetRightmostSetBit(int n) {
        return n & (n - 1);   // n-1 sabse neeche ka 1 flip karta: 1100 & 1011 = 1000
    }
}
