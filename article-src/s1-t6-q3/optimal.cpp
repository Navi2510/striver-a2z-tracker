class Solution {
public:
    // output {sabse zyada, sabse kam}; tie pe jo pehle aaya
    pair<int, int> highLowFreq(vector<int>& arr) {
        unordered_map<int, int> freq;
        vector<int> order;

        // Step 1: ek pass me counts: {10:3, 5:2, 15:1}
        for (int x : arr) {
            if (freq[x]++ == 0) order.push_back(x);
        }

        int maxFreq = 0, minFreq = INT_MAX, maxEle = 0, minEle = 0;   // Step 2: map pe chalke max/min dhoondo
        for (int x : order) {
            int cnt = freq[x];
            if (cnt > maxFreq) {   // strict > → tie pe pehle wala hi rahe
                maxFreq = cnt;
                maxEle = x;
            }

            if (cnt < minFreq) {   // kam count → naya min
                minFreq = cnt;
                minEle = x;
            }
        }

        return {maxEle, minEle};
    }
};
