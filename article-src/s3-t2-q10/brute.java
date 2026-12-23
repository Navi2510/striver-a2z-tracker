class Solution {
    private boolean linearSearch(int[] a, int x) {
        for (int v : a)
            if (v == x) return true;
        return false;
    }

    public int longestConsecutive(int[] nums) {
        int longest = 0;

        for (int x : nums) {   // Step 1: har x se run shuru karke dekho
            int cur = x, cnt = 1;

            while (linearSearch(nums, cur + 1)) {   // Step 2: x+1, x+2 ... array me hai? (linear search)
                cur++;
                cnt++;
            }

            longest = Math.max(longest, cnt);   // best update
        }

        return longest;
    }
}
