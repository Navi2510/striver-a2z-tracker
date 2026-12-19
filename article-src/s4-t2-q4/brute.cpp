class Solution {
    // can we make m bouquets of k adjacent flowers on this day?
    bool possible(vector<int>& bloomDay, int day, int m, int k) {
        int cnt = 0, bouquets = 0;
        for (int d : bloomDay) {
            if (d <= day) cnt++;                      // bloomed: extend the run
            else { bouquets += cnt / k; cnt = 0; }    // run broken
        }
        bouquets += cnt / k;
        return bouquets >= m;
    }
public:
    int minDays(vector<int>& bloomDay, int m, int k) {
        if ((long long) m * k > (long long) bloomDay.size()) return -1;   // not enough flowers
        int mini = INT_MAX, maxi = INT_MIN;
        for (int d : bloomDay) { mini = min(mini, d); maxi = max(maxi, d); }
        for (int day = mini; day <= maxi; day++) {
            if (possible(bloomDay, day, m, k)) return day;
        }
        return -1;
    }
};
