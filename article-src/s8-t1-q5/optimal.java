import java.util.*;

class Solution {
    public int countSetBits(int n) {
        int cnt = 0;
        while (n != 0) {
            n &= n - 1;                            // removes the lowest set bit
            cnt++;
        }
        return cnt;
    }
}
