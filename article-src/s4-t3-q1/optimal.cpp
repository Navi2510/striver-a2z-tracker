class Solution {
    int lowerBound(vector<int>& row, int x) {
        int low = 0, high = (int)row.size() - 1, ans = row.size();
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (row[mid] >= x) {   // lower bound: pehla index jahan value >= 1
                ans = mid;
                high = mid - 1;
            } else low = mid + 1;
        }

        return ans;
    }

public:
    int rowWithMax1s(vector<vector<int>>& mat) {
        int bestCnt = 0, index = -1, m = mat[0].size();

        for (int i = 0; i < (int)mat.size(); i++) {   // Step 1: har row
            int cnt = m - lowerBound(mat[i], 1);      // 1s = m - pehle 1 ka index

            if (cnt > bestCnt) {   // Step 2: best update
                bestCnt = cnt;
                index = i;
            }
        }

        return index;
    }
};
