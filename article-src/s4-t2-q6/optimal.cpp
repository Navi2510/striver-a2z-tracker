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
        int low = maxW, high = sum, ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            int x = mid;
            if (daysNeeded(weights, x) <= days) {
                ans = mid;                            // works: try a smaller value
                high = mid - 1;
            } else {
                low = mid + 1;                        // fails: need a bigger value
            }
        }
        return ans;
    }
};
