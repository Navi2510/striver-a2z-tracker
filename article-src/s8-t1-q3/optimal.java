import java.util.*;

class Solution {
    public boolean isOdd(int n) {
        return (n & 1) == 1;                       // last bit 1 -> odd
    }
}
