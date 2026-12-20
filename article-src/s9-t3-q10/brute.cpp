class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int best = 0;
        for (int i = 0; i < (int)heights.size(); i++) {
            int mn = INT_MAX;
            for (int j = i; j < (int)heights.size(); j++) {   // bars i..j
                mn = min(mn, heights[j]);
                best = max(best, mn * (j - i + 1));
            }
        }
        return best;
    }
};
