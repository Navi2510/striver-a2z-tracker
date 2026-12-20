import java.util.*;

class Solution {
    public int findXOR(int l, int r) {
        int x = 0;
        for (int i = l; i <= r; i++) x ^= i;       // xor every number in the range
        return x;
    }
}
