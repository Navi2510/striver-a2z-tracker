class Solution {
public:
    vector<int> leaders(vector<int>& arr) {
        vector<int> res;
        int maxi = INT_MIN;                                    // max of everything to the right
        for (int i = (int)arr.size() - 1; i >= 0; i--) {
            if (arr[i] >= maxi) res.push_back(arr[i]);         // nothing on the right is bigger
            maxi = max(maxi, arr[i]);
        }
        reverse(res.begin(), res.end());                       // back to left-to-right order
        return res;
    }
};
