class Solution {
public:
    vector<int> findUnion(vector<int>& a, vector<int>& b) {
        int n = a.size(), m = b.size();
        int i = 0, j = 0;
        vector<int> res;
        while (i < n && j < m) {
            if (a[i] <= b[j]) {           // take the smaller (a wins ties)
                if (res.empty() || res.back() != a[i]) res.push_back(a[i]);
                i++;
            } else {
                if (res.empty() || res.back() != b[j]) res.push_back(b[j]);
                j++;
            }
        }
        while (i < n) {                   // leftovers of a
            if (res.empty() || res.back() != a[i]) res.push_back(a[i]);
            i++;
        }
        while (j < m) {                   // leftovers of b
            if (res.empty() || res.back() != b[j]) res.push_back(b[j]);
            j++;
        }
        return res;
    }
};
