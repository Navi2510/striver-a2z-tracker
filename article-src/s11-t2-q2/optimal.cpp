class Solution {
public:
    int kthSmallest(vector<int> arr, int k) {
        priority_queue<int> pq;   // max-heap: sirf k sabse chhote
        for (int x : arr) {
            pq.push(x);   // Step 1: daalo

            if ((int)pq.size() > k) pq.pop();   // Step 2: k se zyada → sabse bada bahar
        }

        return pq.top();   // Step 3: k chhoton me sabse bada = k-th smallest
    }
};
