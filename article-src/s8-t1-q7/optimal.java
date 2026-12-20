import java.util.*;

class Solution {
    public int[] swap(int a, int b) {
        a = a ^ b;                                 // a holds a^b
        b = a ^ b;                                 // (a^b)^b = a
        a = a ^ b;                                 // (a^b)^a = b
        return new int[]{a, b};
    }
}
