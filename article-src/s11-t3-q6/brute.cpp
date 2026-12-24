class Solution {
public:
    vector<int> topKFrequent(vector<int> nums, int k) {
        unordered_map<int, int> cnt;

        for (int x : nums) cnt[x]++;   // Step 1: count
        vector<pair<int, int>> v(cnt.begin(), cnt.end());
        sort(v.begin(), v.end(), [](auto& a, auto& b) {
            return a.second > b.second;
        });   // Step 2: frequency se sort
        vector<int> ans;

        for (int i = 0; i < k; i++) ans.push_back(v[i].first);   // Step 3: pehle k
        return ans;
    }
};
