class Solution {
public:
    // returns {highest-frequency element, lowest-frequency element}
    // ties: the element that appears first in the array wins
    pair<int, int> highLowFreq(vector<int>& arr) {
        unordered_map<int, int> freq;
        vector<int> order;                        // first-appearance order
        for (int x : arr) {
            if (freq[x]++ == 0) order.push_back(x);
        }
        int maxFreq = 0, minFreq = INT_MAX, maxEle = 0, minEle = 0;
        for (int x : order) {
            int cnt = freq[x];
            if (cnt > maxFreq) { maxFreq = cnt; maxEle = x; }
            if (cnt < minFreq) { minFreq = cnt; minEle = x; }
        }
        return {maxEle, minEle};
    }
};
