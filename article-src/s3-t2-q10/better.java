import java.util.Arrays;

class Solution {
    public int longestConsecutive(int[] nums) {
        if (nums.length == 0) return 0;
        int[] a = nums.clone();

        Arrays.sort(a);   // Step 1: sort: [1,2,3,4,100,200]
        long lastSmaller = Long.MIN_VALUE;
        int cnt = 0, longest = 1;
        for (int x : a) {
            if (x - 1 == lastSmaller) {   // Step 2: pichhle ka +1 → run aage
                cnt++;
                lastSmaller = x;
            } else if (x != lastSmaller) {   // naya run (duplicate skip)
                cnt = 1;
                lastSmaller = x;
            }

            longest = Math.max(longest, cnt);   // best update
        }

        return longest;
    }
}
