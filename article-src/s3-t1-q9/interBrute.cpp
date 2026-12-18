class Solution {
public:
    vector<int> findIntersection(vector<int>& a, vector<int>& b) {
        int n = a.size(), m = b.size();
        vector<bool> vis(m, false);       // b[j] already matched?
        vector<int> res;
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < m; j++) {
                if (a[i] == b[j] && !vis[j]) {
                    res.push_back(a[i]);
                    vis[j] = true;        // use each b[j] only once
                    break;
                }
                if (b[j] > a[i]) break;   // sorted: no match further right
            }
        }
        return res;
    }
};
