import java.util.*;

class Solution {
    public int[] swap(int a, int b) {
        a = a ^ b;   // Step 1: a = 13^9 = 4 (dono ki info)

        b = a ^ b;   // Step 2: b = 4^9 = 13 (purana a)

        a = a ^ b;   // Step 3: a = 4^13 = 9 (purana b)
        return new int[] {a, b};
    }
}
