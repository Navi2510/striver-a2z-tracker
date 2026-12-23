class Solution {
public:
    vector<int> maxSlidingWindow(vector<int>& nums, int k) {
        vector<int> ans;
        deque<int> dq;   // indices, values front se back decreasing
        for (int i = 0; i < (int)nums.size(); i++) {
            if (!dq.empty() && dq.front() <= i - k) dq.pop_front();   // Step 1: front window se bahar → hatao

            // Step 2: chhote/equal ab kabhi max nahi → peeche se hatao
            while (!dq.empty() && nums[dq.back()] <= nums[i]) dq.pop_back();
            dq.push_back(i);   // index jodo

            if (i >= k - 1) ans.push_back(nums[dq.front()]);   // Step 3: window poori → front = max
        }

        return ans;
    }
};
