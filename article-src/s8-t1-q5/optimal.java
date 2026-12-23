import java.util.*;

class Solution {
    public int countSetBits(int n) {
        int cnt = 0;
        while (n != 0) {
            n &= n - 1;   // sabse neeche ka 1 hatao: 1101 → 1100 → 1000 → 0
            cnt++;        // ek set bit gina
        }

        return cnt;
    }
}
