class Solution {
public:
    int majorityElement(vector<int>& nums) {
        int cnt = 0, el = 0;   // Step 1: candidate aur uske votes
        for (int x : nums) {
            if (cnt == 0) {   // votes 0 → naya candidate
                el = x;
                cnt = 1;

            } else if (x == el)

                cnt++;   // Step 2: same value → vote for
            else
                cnt--;   // alag value → ek vote cancel
        }

        return el;   // Step 3: bacha hua candidate = majority
    }
};
