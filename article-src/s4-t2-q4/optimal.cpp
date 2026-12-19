class Solution {
    bool possible(vector<int>& bloomDay, int day, int m, int k) {
        int cnt = 0, bouquets = 0;
        for (int d : bloomDay) {
            if (d <= day) cnt++;
            else { bouquets += cnt / k; cnt = 0; }
        }
        bouquets += cnt / k;
        return bouquets >= m;
    }
public:
    int minDays(vector<int>& bloomDay, int m, int k) {
        if ((long long) m * k > (long long) bloomDay.size()) return -1;   // not enough flowers
        int low = INT_MAX, high = INT_MIN;
        for (int d : bloomDay) { low = min(low, d); high = max(high, d); }
        int ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (possible(bloomDay, mid, m, k)) {
                ans = mid;                            // works: try an earlier day
                high = mid - 1;
            } else {
                low = mid + 1;
            }
        }
        return ans;
    }
};
