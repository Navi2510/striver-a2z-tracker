class Solution {
    // first index with value >= x in a sorted row
    int lowerBound(vector<int>& row, int x) {
        int low = 0, high = (int) row.size() - 1, ans = row.size();
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (row[mid] >= x) { ans = mid; high = mid - 1; }
            else low = mid + 1;
        }
        return ans;
    }
public:
    int rowWithMax1s(vector<vector<int>>& mat) {
        int bestCnt = 0, index = -1, m = mat[0].size();
        for (int i = 0; i < (int) mat.size(); i++) {
            int cnt = m - lowerBound(mat[i], 1);      // ones = m - first index of 1
            if (cnt > bestCnt) { bestCnt = cnt; index = i; }
        }
        return index;
    }
};
