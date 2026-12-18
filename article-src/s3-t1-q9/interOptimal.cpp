class Solution {
public:
    vector<int> findIntersection(vector<int>& a, vector<int>& b) {
        int i = 0, j = 0;
        vector<int> res;
        while (i < a.size() && j < b.size()) {
            if (a[i] < b[j]) {
                i++;                      // a[i] too small to match
            } else if (b[j] < a[i]) {
                j++;                      // b[j] too small to match
            } else {
                res.push_back(a[i]);      // equal: common element
                i++;
                j++;
            }
        }
        return res;
    }
};
