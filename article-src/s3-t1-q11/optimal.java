class Solution {
    public int findMaxConsecutiveOnes(int[] nums) {
        int cnt = 0, maxi = 0;
        for (int x : nums) {
            if (x == 1) {
                cnt++;                    // streak continues
                maxi = Math.max(maxi, cnt);
            } else {
                cnt = 0;                  // a 0 breaks the streak
            }
        }
        return maxi;
    }
}
