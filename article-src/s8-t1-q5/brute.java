import java.util.*;

class Solution {
    public int countSetBits(int n) {
        int cnt = 0;
        while (n > 0) {
            if (n % 2 == 1) cnt++;   // Step 1: last binary digit 1?

            n /= 2;   // Step 2: use hatao
        }

        return cnt;
    }
}
