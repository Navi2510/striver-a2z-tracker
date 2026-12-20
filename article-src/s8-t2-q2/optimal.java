import java.util.*;

class Solution {
    public int getOddOccurrence(int[] arr) {
        int x = 0;
        for (int v : arr) x ^= v;                  // pairs cancel: v ^ v = 0
        return x;
    }
}
