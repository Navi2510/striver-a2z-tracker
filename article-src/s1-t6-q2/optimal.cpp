class Solution {
public:
    // output: [value, count] pairs, pehli baar aane ke order me
    vector<pair<int, int>> countFreq(vector<int>& arr) {
        unordered_map<int, int> freq;   // value → count
        vector<int> order;

        // Step 1: array ek baar padho
        for (int x : arr) {
            if (freq[x]++ == 0) order.push_back(x);   // count +1: 10 → 1, 2, 3
        }

        vector<pair<int, int>> res;

        // Step 2: map se [value, count] list banao
        for (int x : order) res.push_back({x, freq[x]});
        return res;
    }
};
