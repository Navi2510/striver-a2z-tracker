import java.util.*;

class Solution {
    public boolean checkKthBit(int n, int k) {
        return ((n >> k) & 1) == 1;   // bit k ko position 0 pe lao: 13>>2 = 3, 3&1 = 1
    }
}
