class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        int n = nums.size();
        vector<int> ls;
        for (int i = 0; i < n; i++) {
            // already answer me hai
            if (find(ls.begin(), ls.end(), nums[i]) != ls.end()) continue;
            int cnt = 0;
            for (int j = 0; j < n; j++) {
                if (nums[j] == nums[i]) cnt++;   // Step 1: poore array me gino
            }

            if (cnt > n / 3) ls.push_back(nums[i]);   // Step 2: n/3 se zyada → answer
            if (ls.size() == 2) break;                // max 2 hi ho sakte
        }

        sort(ls.begin(), ls.end());
        return ls;
    }
};
