class Solution {
public:
    int findMaxConsecutiveOnes(vector<int>& nums) {
        int cnt = 0, maxi = 0;   // Step 1: chalti streak aur best
        for (int x : nums) {
            if (x == 1) {   // Step 2: 1 → streak badhao
                cnt++;
                maxi = max(maxi, cnt);   // best update
            } else {
                cnt = 0;   // Step 3: 0 → streak reset
            }
        }

        return maxi;
    }
};
