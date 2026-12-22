import java.util.*;

class Solution {
    public int setRightmostUnsetBit(int n) {
        return n | (n + 1);   // n+1 sabse neeche ka 0 flip karta: 1100 | 1101 = 1101
    }
}
