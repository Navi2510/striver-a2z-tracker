class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        int n = nums.size();
        vector<int> ls;
        for (int i = 0; i < n; i++) {
            if (find(ls.begin(), ls.end(), nums[i]) != ls.end()) continue;   // already an answer
            int cnt = 0;
            for (int j = 0; j < n; j++) {
                if (nums[j] == nums[i]) cnt++;
            }
            if (cnt > n / 3) ls.push_back(nums[i]);
            if (ls.size() == 2) break;                    // at most 2 such elements
        }
        sort(ls.begin(), ls.end());
        return ls;
    }
};
