class Solution {
public:
    vector<int> topKFrequent(vector<int> nums, int k) {
        unordered_map<int, int> cnt;

        for (int x : nums) cnt[x]++;                                                          // Step 1: count
        priority_queue<pair<int, int>, vector<pair<int, int>>, greater<pair<int, int>>> pq;   // min-heap: {freq, value}
        for (auto& [v, c] : cnt) {
            pq.push({c, v});                    // Step 2: daalo
            if ((int)pq.size() > k) pq.pop();   // k se zyada → sabse kam frequency bahar
        }
        vector<int> ans;

        while (!pq.empty()) {   // Step 3: heap me bache k
            ans.push_back(pq.top().second);
            pq.pop();
        }
        return ans;
    }
};
