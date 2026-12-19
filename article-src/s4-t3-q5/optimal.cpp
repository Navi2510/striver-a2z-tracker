class Solution {
    // number of values <= x in a sorted row (= upper bound)
    int upperBound(vector<int>& row, int x) {
        int low = 0, high = (int) row.size() - 1, ans = row.size();
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (row[mid] > x) { ans = mid; high = mid - 1; }
            else low = mid + 1;
        }
        return ans;
    }
    int countSmallEqual(vector<vector<int>>& mat, int x) {
        int cnt = 0;
        for (auto& row : mat) cnt += upperBound(row, x);
        return cnt;
    }
public:
    int median(vector<vector<int>>& mat) {
        int n = mat.size(), m = mat[0].size();
        int low = INT_MAX, high = INT_MIN;
        for (auto& row : mat) { low = min(low, row[0]); high = max(high, row[m - 1]); }
        int req = (n * m) / 2;                        // median has exactly req values before it
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (countSmallEqual(mat, mid) <= req) low = mid + 1;   // too few values <= mid
            else high = mid - 1;
        }
        return low;                                   // smallest x with count(<= x) > req
    }
};
