import java.util.*;

class Solution {
    public boolean isPowerOfTwo(int n) {
        if (n <= 0) return false;   // 0/negative power nahi

        while (n % 2 == 0) n /= 2;   // Step 1: 2 ke factors hatao: 16 → 1

        return n == 1;   // Step 2: sirf 2 the → 1 bacha
    }
}
