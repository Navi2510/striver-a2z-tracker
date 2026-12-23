import java.util.*;

class Solution {
    public boolean checkKthBit(int n, int k) {
        for (int i = 0; i < k; i++) n /= 2;   // Step 1: last k binary digits hatao: 13 → 6 → 3

        return n % 2 == 1;   // Step 2: ab last digit = bit k
    }
}
