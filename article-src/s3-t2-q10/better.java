import java.util.Arrays;

class Solution {
    public int longestConsecutive(int[] nums) {
        if (nums.length == 0) return 0;
        int[] a = nums.clone();
        Arrays.sort(a);
        long lastSmaller = Long.MIN_VALUE;
        int cnt = 0, longest = 1;
        for (int x : a) {
            if (x - 1 == lastSmaller) {                        // continues the run
                cnt++;
                lastSmaller = x;
            } else if (x != lastSmaller) {                     // new run (duplicates are skipped)
                cnt = 1;
                lastSmaller = x;
            }
            longest = Math.max(longest, cnt);
        }
        return longest;
    }
}
