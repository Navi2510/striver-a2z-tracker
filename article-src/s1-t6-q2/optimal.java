import java.util.*;

class Solution {
    // output: [value, count] pairs, pehli baar aane ke order me
    public List<int[]> countFreq(int[] arr) {
        LinkedHashMap<Integer, Integer> freq = new LinkedHashMap<>();   // value → count

        // Step 1: array ek baar padho
        for (int x : arr) {
            freq.put(x, freq.getOrDefault(x, 0) + 1);   // count +1: 10 → 1, 2, 3
        }

        List<int[]> res = new ArrayList<>();

        // Step 2: map se [value, count] list banao
        for (Map.Entry<Integer, Integer> e : freq.entrySet()) {
            res.add(new int[] {e.getKey(), e.getValue()});
        }

        return res;
    }
}
