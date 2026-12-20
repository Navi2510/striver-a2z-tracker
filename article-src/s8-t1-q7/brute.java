import java.util.*;

class Solution {
    public int[] swap(int a, int b) {
        int temp = a;                              // keep a safe
        a = b;
        b = temp;
        return new int[]{a, b};
    }
}
