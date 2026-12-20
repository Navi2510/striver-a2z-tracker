import java.util.*;

class Solution {
    public int[] twoOddNum(int[] arr) {
        Map<Integer, Integer> freq = new HashMap<>();
        for (int x : arr) freq.put(x, freq.getOrDefault(x, 0) + 1);
        List<Integer> odd = new ArrayList<>();
        for (Map.Entry<Integer, Integer> e : freq.entrySet())
            if (e.getValue() % 2 == 1) odd.add(e.getKey());
        int a = odd.get(0), b = odd.get(1);
        return new int[]{Math.max(a, b), Math.min(a, b)};      // larger first
    }
}
