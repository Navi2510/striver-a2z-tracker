class Solution {
public:
    int largestRectangleArea(vector<int>& heights) {
        int best = 0;

        for (int i = 0; i < (int)heights.size(); i++) {   // Step 1: har start

            int mn = INT_MAX;   // Step 2: bars i..j ki min height
            for (int j = i; j < (int)heights.size(); j++) {
                mn = min(mn, heights[j]);
                best = max(best, mn * (j - i + 1));   // area = min × width
            }
        }

        return best;
    }
};
