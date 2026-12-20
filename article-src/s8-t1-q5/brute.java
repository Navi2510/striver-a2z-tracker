import java.util.*;

class Solution {
    public int countSetBits(int n) {
        int cnt = 0;
        while (n > 0) {
            if (n % 2 == 1) cnt++;                 // last binary digit
            n /= 2;
        }
        return cnt;
    }
}
