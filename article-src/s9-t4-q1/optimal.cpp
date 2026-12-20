class Solution {
public:
    vector<int> maxSlidingWindow(vector<int>& nums, int k) {
        vector<int> ans;
        deque<int> dq;                                     // indices, values decreasing front -> back
        for (int i = 0; i < (int)nums.size(); i++) {
            if (!dq.empty() && dq.front() <= i - k) dq.pop_front();   // front left the window
            while (!dq.empty() && nums[dq.back()] <= nums[i]) dq.pop_back();   // can never be max again
            dq.push_back(i);
            if (i >= k - 1) ans.push_back(nums[dq.front()]);   // front = window maximum
        }
        return ans;
    }
};
