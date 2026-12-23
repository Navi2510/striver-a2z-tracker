class Solution {
    int needed(vector<int>& st, double dist) {
        int cnt = 0;
        for (int i = 1; i < (int)st.size(); i++) {
            int inBetween = (int)((st[i] - st[i - 1]) / dist);          // is gap me kitne stations (d tak ke sections ke liye)
            if ((st[i] - st[i - 1]) == dist * inBetween) inBetween--;   // exact fit → ek kam
            cnt += inBetween;
        }

        return cnt;
    }

public:
    double minmaxGasDist(vector<int>& stations, int k) {
        double low = 0, high = 0;

        // Step 1: high = sabse bada gap
        for (int i = 1; i < (int)stations.size(); i++) high = max(high, (double)(stations[i] - stations[i - 1]));
        double diff = 1e-6;

        while (high - low > diff) {   // Step 2: decimal binary search (10^-6 precision)
            double mid = (low + high) / 2.0;
            if (needed(stations, mid) > k)
                low = mid;   // zyada stations → distance badhao
            else
                high = mid;   // chalta → aur chhota try
        }

        return high;   // Step 3
    }
};
