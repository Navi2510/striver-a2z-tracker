import java.util.*;

class Solution {
    public int getOddOccurrence(int[] arr) {
        int x = 0;
        for (int v : arr) x ^= v;   // sab XOR: pairs cancel (v^v = 0), odd wala bachta
        return x;
    }
}
