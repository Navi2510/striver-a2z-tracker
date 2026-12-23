import java.util.*;

class Solution {
    public int countSetBits(int n) {
        int cnt = 0;
        while (n > 0) {
            cnt += n & 1;   // Step 1: last bit jodo

            n >>= 1;   // Step 2: shift karke hatao
        }

        return cnt;
    }
}
