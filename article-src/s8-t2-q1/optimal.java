import java.util.*;

class Solution {
    public int minBitFlips(int start, int goal) {
        int x = start ^ goal, cnt = 0;             // 1 exactly where the bits differ
        while (x != 0) {
            x &= x - 1;                            // drop one set bit
            cnt++;
        }
        return cnt;
    }
}
