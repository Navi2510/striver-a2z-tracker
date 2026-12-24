class Solution {
public:
    int eraseOverlapIntervals(vector<vector<int>>& intervals) {
        // Step 1: jaldi khatam hone wala pehle
        vector<vector<int>> a = intervals;
        sort(a.begin(), a.end(), [](auto& x, auto& y) {
            return x[1] < y[1];
        });
        int keep = 1, lastEnd = a[0][1];

        // Step 2: jo lastEnd ke baad shuru ho, rakho
        for (int i = 1; i < (int)a.size(); i++) {
            if (a[i][0] >= lastEnd) {   // chhoona allowed
                keep++;
                lastEnd = a[i][1];
            }
        }

        // Step 3: baaki hatane padenge
        return a.size() - keep;
    }
};
