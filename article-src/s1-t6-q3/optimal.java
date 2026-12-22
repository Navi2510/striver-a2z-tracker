import java.util.*;

class Solution {
    // output {sabse zyada, sabse kam}; tie pe jo pehle aaya
    public int[] highLowFreq(int[] arr) {
        LinkedHashMap<Integer, Integer> freq = new LinkedHashMap<>();
        // Step 1: ek pass me counts: {10:3, 5:2, 15:1}
        for (int x : arr) freq.put(x, freq.getOrDefault(x, 0) + 1);
        int maxFreq = 0, minFreq = Integer.MAX_VALUE, maxEle = 0, minEle = 0;   // Step 2: map pe chalke max/min dhoondo
        for (Map.Entry<Integer, Integer> e : freq.entrySet()) {
            int cnt = e.getValue();
            if (cnt > maxFreq) { maxFreq = cnt; maxEle = e.getKey(); }   // strict > → tie pe pehle wala hi rahe
            if (cnt < minFreq) { minFreq = cnt; minEle = e.getKey(); }   // kam count → naya min
        }
        return new int[]{maxEle, minEle};
    }
}
