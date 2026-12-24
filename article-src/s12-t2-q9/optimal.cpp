class Solution {
public:
    vector<vector<int>> insert(vector<vector<int>>& intervals, vector<int>& newInterval) {
        vector<vector<int>> res;
        int i = 0, n = intervals.size();
        int s = newInterval[0], e = newInterval[1];

        // Step 1: naye se pehle khatam hone wale → as it is
        while (i < n && intervals[i][1] < s) res.push_back(intervals[i++]);

        // Step 2: overlap wale → naye me merge
        while (i < n && intervals[i][0] <= e) {
            s = min(s, intervals[i][0]);
            e = max(e, intervals[i][1]);
            i++;
        }
        res.push_back({s, e});

        // Step 3: baaki → as it is
        while (i < n) res.push_back(intervals[i++]);
        return res;
    }
};
