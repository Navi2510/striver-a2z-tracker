import java.util.*;

class Solution {
    public int[] topKFrequent(int[] nums, int k) {
        Map<Integer, Integer> cnt = new HashMap<>();

        for (int x : nums) cnt.merge(x, 1, Integer::sum);   // Step 1: count
        List<Integer> keys = new ArrayList<>(cnt.keySet());

        keys.sort((a, b) -> cnt.get(b) - cnt.get(a));   // Step 2: frequency se sort (zyada pehle)
        int[] ans = new int[k];

        for (int i = 0; i < k; i++) ans[i] = keys.get(i);   // Step 3: pehle k
        return ans;
    }
}
