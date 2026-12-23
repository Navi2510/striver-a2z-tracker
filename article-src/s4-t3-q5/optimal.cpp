class Solution {
    int upperBound(vector<int>& row, int x) {
        int low = 0, high = (int)row.size() - 1, ans = row.size();
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (row[mid] > x) {   // upper bound = row me <= x kitne
                ans = mid;
                high = mid - 1;
            } else low = mid + 1;
        }

        return ans;
    }

    int countSmallEqual(vector<vector<int>>& mat, int x) {
        int cnt = 0;
        for (auto& row : mat) cnt += upperBound(row, x);   // har row ka count jodo
        return cnt;
    }

public:
    int median(vector<vector<int>>& mat) {
        int n = mat.size(), m = mat[0].size();
        int low = INT_MAX, high = INT_MIN;

        for (auto& row : mat) {   // Step 1: value range: sabse chhota first .. sabse bada last
            low = min(low, row[0]);
            high = max(high, row[m - 1]);
        }

        int req = (n * m) / 2;   // median se pehle exactly req values
        while (low <= high) {
            int mid = low + (high - low) / 2;

            if (countSmallEqual(mat, mid) <= req)

                low = mid + 1;   // Step 2: <= mid wale kam → bada x chahiye
            else
                high = mid - 1;   // zyada → ye ya chhota answer
        }

        return low;   // Step 3: sabse chhota x jiske <= wale req se zyada
    }
};
