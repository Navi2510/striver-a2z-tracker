import java.util.*;

class Solution {
    // returns [value, count] pairs in order of first appearance
    public List<int[]> countFreq(int[] arr) {
        LinkedHashMap<Integer, Integer> freq = new LinkedHashMap<>();   // keeps insertion order
        for (int x : arr) {
            freq.put(x, freq.getOrDefault(x, 0) + 1);
        }
        List<int[]> res = new ArrayList<>();
        for (Map.Entry<Integer, Integer> e : freq.entrySet()) {
            res.add(new int[]{e.getKey(), e.getValue()});
        }
        return res;
    }
}
