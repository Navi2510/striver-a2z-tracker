import java.util.*;

class Solution {
    public int getOddOccurrence(int[] arr) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : arr) freq.put(x, freq.getOrDefault(x, 0) + 1);
        for (Map.Entry<Integer, Integer> e : freq.entrySet())
            if (e.getValue() % 2 == 1) return e.getKey();
        return -1;
    }
}
