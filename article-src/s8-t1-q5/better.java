import java.util.*;

class Solution {
    public int countSetBits(int n) {
        int cnt = 0;
        while (n > 0) {
            cnt += n & 1;                          // add the last bit
            n >>= 1;                               // shift it out
        }
        return cnt;
    }
}
