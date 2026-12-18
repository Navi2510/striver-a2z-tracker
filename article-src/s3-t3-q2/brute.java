import java.util.*;

class Solution {
    public List<Integer> majorityElement(int[] nums) {
        int n = nums.length;
        List<Integer> ls = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            if (ls.contains(nums[i])) continue;           // already an answer
            int cnt = 0;
            for (int j = 0; j < n; j++) {
                if (nums[j] == nums[i]) cnt++;
            }
            if (cnt > n / 3) ls.add(nums[i]);
            if (ls.size() == 2) break;                    // at most 2 such elements
        }
        Collections.sort(ls);
        return ls;
    }
}
