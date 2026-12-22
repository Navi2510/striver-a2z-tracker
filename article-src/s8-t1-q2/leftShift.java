import java.util.*;

class Solution {
    public boolean checkKthBit(int n, int k) {
        return (n & (1 << k)) != 0;   // mask me sirf bit k: 1<<2 = 0100; 1101 & 0100 ≠ 0 → set
    }
}
