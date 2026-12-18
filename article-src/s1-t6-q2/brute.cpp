class Solution {
public:
    // returns {value, count} pairs in order of first appearance
    vector<pair<int, int>> countFreq(vector<int>& arr) {
        int n = arr.size();
        vector<bool> visited(n, false);
        vector<pair<int, int>> res;
        for (int i = 0; i < n; i++) {
            if (visited[i]) continue;             // already counted
            int cnt = 1;
            for (int j = i + 1; j < n; j++) {
                if (arr[j] == arr[i]) {
                    visited[j] = true;
                    cnt++;
                }
            }
            res.push_back({arr[i], cnt});
        }
        return res;
    }
};
