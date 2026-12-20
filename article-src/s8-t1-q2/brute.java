import java.util.*;

class Solution {
    public boolean checkKthBit(int n, int k) {
        for (int i = 0; i < k; i++) n /= 2;       // drop the last k binary digits
        return n % 2 == 1;                         // last digit now = bit k
    }
}
