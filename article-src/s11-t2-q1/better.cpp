class Solution {
public:
    int findKthLargest(vector<int> nums, int k) {
        priority_queue<int> pq(nums.begin(), nums.end());   // Step 1: max-heap me sab

        for (int i = 0; i < k - 1; i++) pq.pop();   // Step 2: k-1 bade nikaalo

        return pq.top();   // Step 3: ab top = k-th largest
    }
};
