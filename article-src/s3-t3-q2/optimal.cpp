class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        int cnt1 = 0, cnt2 = 0, el1 = INT_MIN, el2 = INT_MIN;
        for (int x : nums) {                              // 1. find two candidates
            if (cnt1 == 0 && x != el2) { cnt1 = 1; el1 = x; }
            else if (cnt2 == 0 && x != el1) { cnt2 = 1; el2 = x; }
            else if (x == el1) cnt1++;
            else if (x == el2) cnt2++;
            else { cnt1--; cnt2--; }                      // x cancels one vote of each
        }
        cnt1 = 0; cnt2 = 0;                               // 2. verify them
        for (int x : nums) {
            if (x == el1) cnt1++;
            else if (x == el2) cnt2++;
        }
        vector<int> ls;
        int mini = nums.size() / 3 + 1;
        if (cnt1 >= mini) ls.push_back(el1);
        if (cnt2 >= mini) ls.push_back(el2);
        sort(ls.begin(), ls.end());
        return ls;
    }
};
