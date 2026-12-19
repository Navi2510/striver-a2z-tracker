class Solution {
    // days needed if the ship carries at most cap per day
    int daysNeeded(vector<int>& weights, int cap) {
        int d = 1, load = 0;
        for (int w : weights) {
            if (load + w > cap) { d++; load = w; }   // start a new day
            else load += w;
        }
        return d;
    }
public:
    int shipWithinDays(vector<int>& weights, int days) {
        int maxW = 0, sum = 0;
        for (int w : weights) { maxW = max(maxW, w); sum += w; }
        for (int x = maxW; x <= sum; x++) {
            if (daysNeeded(weights, x) <= days) return x;                       // first value that works
        }
        return -1;
    }
};
