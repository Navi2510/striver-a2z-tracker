import java.util.*;

class Solution {
    public List<Integer> majorityElement(int[] nums) {
        int n = nums.length, mini = n / 3 + 1;   // count exactly mini hote hi n/3 cross
        HashMap<Integer, Integer> freq = new HashMap<>();
        List<Integer> ls = new ArrayList<>();
        for (int x : nums) {
            freq.put(x, freq.getOrDefault(x, 0) + 1);   // Step 1: count badhao

            if (freq.get(x) == mini) ls.add(x);   // Step 2: mini pe pahuncha → ek hi baar add
            if (ls.size() == 2) break;            // 2 mil gaye → stop
        }

        Collections.sort(ls);
        return ls;
    }
}
