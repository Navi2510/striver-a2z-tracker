class Solution {
public:
    int findKthLargest(vector<int> nums, int k) {
        priority_queue<int, vector<int>, greater<int>> pq;   // min-heap: sirf k sabse bade
        for (int x : nums) {
            pq.push(x);   // Step 1: daalo

            if ((int)pq.size() > k) pq.pop();   // Step 2: k se zyada → sabse chhota bahar
        }

        return pq.top();   // Step 3: k bado me sabse chhota = k-th largest
    }
};
