import java.util.*;

class Solution {
    @SuppressWarnings("unchecked")
    public int[] topKFrequent(int[] nums, int k) {
        Map<Integer, Integer> cnt = new HashMap<>();

        for (int x : nums) cnt.merge(x, 1, Integer::sum);     // Step 1: count
        List<Integer>[] bucket = new List[nums.length + 1];   // bucket[f] = jo values f baar aayi
        for (int key : cnt.keySet()) {
            int f = cnt.get(key);
            if (bucket[f] == null) bucket[f] = new ArrayList<>();

            bucket[f].add(key);   // Step 2: value ko uski frequency wale bucket me
        }
        int[] ans = new int[k];
        int idx = 0;

        for (int f = nums.length; f >= 1 && idx < k; f--)   // Step 3: badi frequency se neeche
            if (bucket[f] != null)
                for (int v : bucket[f])
                    if (idx < k) ans[idx++] = v;
        return ans;
    }
}
