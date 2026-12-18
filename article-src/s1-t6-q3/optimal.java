import java.util.*;

class Solution {
    // returns {highest-frequency element, lowest-frequency element}
    // ties: the element that appears first in the array wins
    public int[] highLowFreq(int[] arr) {
        LinkedHashMap<Integer, Integer> freq = new LinkedHashMap<>();   // first-appearance order
        for (int x : arr) freq.put(x, freq.getOrDefault(x, 0) + 1);
        int maxFreq = 0, minFreq = Integer.MAX_VALUE, maxEle = 0, minEle = 0;
        for (Map.Entry<Integer, Integer> e : freq.entrySet()) {
            int cnt = e.getValue();
            if (cnt > maxFreq) { maxFreq = cnt; maxEle = e.getKey(); }
            if (cnt < minFreq) { minFreq = cnt; minEle = e.getKey(); }
        }
        return new int[]{maxEle, minEle};
    }
}
