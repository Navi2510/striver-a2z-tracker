class KthLargest {
    int k;
    priority_queue<int, vector<int>, greater<int>> pq;   // min-heap: sirf k sabse bade
public:
    KthLargest(int k, vector<int> nums) : k(k) {
        for (int x : nums) add(x);
    }

    int add(int val) {
        pq.push(val);   // Step 1: daalo

        if ((int)pq.size() > k) pq.pop();   // Step 2: k se zyada → sabse chhota bahar

        return pq.top();   // Step 3: top = k-th largest
    }
};
