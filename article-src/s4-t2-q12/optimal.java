class Solution {
    // stations needed so that no section is longer than dist
    private int needed(int[] st, double dist) {
        int cnt = 0;
        for (int i = 1; i < st.length; i++) {
            int inBetween = (int) ((st[i] - st[i - 1]) / dist);
            if ((st[i] - st[i - 1]) == dist * inBetween) inBetween--;   // exact fit needs one less
            cnt += inBetween;
        }
        return cnt;
    }

    public double minmaxGasDist(int[] stations, int k) {
        double low = 0, high = 0;
        for (int i = 1; i < stations.length; i++) high = Math.max(high, stations[i] - stations[i - 1]);
        double diff = 1e-6;
        while (high - low > diff) {
            double mid = (low + high) / 2.0;
            if (needed(stations, mid) > k) low = mid; // too many stations: allow bigger distance
            else high = mid;
        }
        return high;
    }
}
