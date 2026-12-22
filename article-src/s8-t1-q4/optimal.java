import java.util.*;

class Solution {
    public boolean isPowerOfTwo(int n) {
        return n > 0 && (n & (n - 1)) == 0;   // ek hi set bit: 10000 & 01111 = 0
    }
}
