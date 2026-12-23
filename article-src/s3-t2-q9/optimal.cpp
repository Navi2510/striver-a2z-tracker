class Solution {
public:
    vector<int> leaders(vector<int>& arr) {
        vector<int> res;
        int maxi = INT_MIN;   // right side ka max

        for (int i = (int)arr.size() - 1; i >= 0; i--) {   // Step 1: right se chalo

            if (arr[i] >= maxi) res.push_back(arr[i]);   // Step 2: right me sab se bada/equal → leader
            maxi = max(maxi, arr[i]);                    // max update
        }

        reverse(res.begin(), res.end());   // Step 3: left-to-right order me
        return res;
    }
};
