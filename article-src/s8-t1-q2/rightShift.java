import java.util.*;

class Solution {
    public boolean checkKthBit(int n, int k) {
        return ((n >> k) & 1) == 1;                // bring bit k to position 0
    }
}
