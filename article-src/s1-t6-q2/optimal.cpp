class Solution {
public:
    // returns {value, count} pairs in order of first appearance
    vector<pair<int, int>> countFreq(vector<int>& arr) {
        unordered_map<int, int> freq;
        vector<int> order;                        // first-appearance order
        for (int x : arr) {
            if (freq[x]++ == 0) order.push_back(x);
        }
        vector<pair<int, int>> res;
        for (int x : order) res.push_back({x, freq[x]});
        return res;
    }
};
