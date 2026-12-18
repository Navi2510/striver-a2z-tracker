class Solution {
public:
    int findMaxConsecutiveOnes(vector<int>& nums) {
        int cnt = 0, maxi = 0;
        for (int x : nums) {
            if (x == 1) {
                cnt++;                    // streak continues
                maxi = max(maxi, cnt);
            } else {
                cnt = 0;                  // a 0 breaks the streak
            }
        }
        return maxi;
    }
};
