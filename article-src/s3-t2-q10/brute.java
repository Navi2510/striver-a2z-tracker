class Solution {
    private boolean linearSearch(int[] a, int x) {
        for (int v : a) if (v == x) return true;
        return false;
    }

    public int longestConsecutive(int[] nums) {
        int longest = 0;
        for (int x : nums) {
            int cur = x, cnt = 1;
            while (linearSearch(nums, cur + 1)) {              // extend x, x+1, x+2, ...
                cur++;
                cnt++;
            }
            longest = Math.max(longest, cnt);
        }
        return longest;
    }
}
