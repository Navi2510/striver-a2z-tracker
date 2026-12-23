import java.util.*;

class Solution {
    // output {sabse zyada, sabse kam}; tie pe jo pehle aaya
    public int[] highLowFreq(int[] arr) {
        LinkedHashMap<Integer, Integer> freq = new LinkedHashMap<>();

        // Step 1: ek pass me counts: {10:3, 5:2, 15:1}
        for (int x : arr) freq.put(x, freq.getOrDefault(x, 0) + 1);

        // Step 2: map pe chalke max/min dhoondo
        int maxFreq = 0, minFreq = Integer.MAX_VALUE, maxEle = 0, minEle = 0;
        for (Map.Entry<Integer, Integer> e : freq.entrySet()) {
            int cnt = e.getValue();
            if (cnt > maxFreq) {   // strict > → tie pe pehle wala hi rahe
                maxFreq = cnt;
                maxEle = e.getKey();
            }

            if (cnt < minFreq) {   // kam count → naya min
                minFreq = cnt;
                minEle = e.getKey();
            }
        }

        return new int[] {maxEle, minEle};
    }
}
