import java.util.*;

class Solution {
    public List<Integer> majorityElement(int[] nums) {
        int n = nums.length, mini = n / 3 + 1;           // a count of exactly mini crosses n/3
        HashMap<Integer, Integer> freq = new HashMap<>();
        List<Integer> ls = new ArrayList<>();
        for (int x : nums) {
            freq.put(x, freq.getOrDefault(x, 0) + 1);
            if (freq.get(x) == mini) ls.add(x);           // add exactly once
            if (ls.size() == 2) break;
        }
        Collections.sort(ls);
        return ls;
    }
}
