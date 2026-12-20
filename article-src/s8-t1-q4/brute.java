import java.util.*;

class Solution {
    public boolean isPowerOfTwo(int n) {
        if (n <= 0) return false;
        while (n % 2 == 0) n /= 2;                 // strip factors of 2
        return n == 1;                             // only 2s were there
    }
}
