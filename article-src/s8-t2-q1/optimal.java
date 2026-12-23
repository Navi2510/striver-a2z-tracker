import java.util.*;

class Solution {
    public int minBitFlips(int start, int goal) {
        int x = start ^ goal, cnt = 0;   // Step 1: XOR → jahan bits alag wahan 1: 1010^0111 = 1101
        while (x != 0) {
            x &= x - 1;   // Step 2: set bits gino (ek-ek hatao)
            cnt++;
        }

        return cnt;
    }
}
