import java.util.*;

class Solution {
    public int getOddOccurrence(int[] arr) {
        Map<Integer, Integer> freq = new HashMap<>();

        for (int x : arr) freq.put(x, freq.getOrDefault(x, 0) + 1);   // Step 1: har value gino
        for (Map.Entry<Integer, Integer> e : freq.entrySet())

            if (e.getValue() % 2 == 1) return e.getKey();   // Step 2: odd count wala
        return -1;
    }
}
