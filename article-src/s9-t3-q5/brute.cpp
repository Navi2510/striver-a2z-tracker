class Solution {
public:
    int trap(vector<int>& height) {
        int n = height.size(), water = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har bar
            int leftMax = 0, rightMax = 0;
            // left ka max
            for (int j = 0; j <= i; j++) leftMax = max(leftMax, height[j]);
            // right ka max
            for (int j = i; j < n; j++) rightMax = max(rightMax, height[j]);

            water += min(leftMax, rightMax) - height[i];   // Step 2: min(leftMax, rightMax) - height
        }

        return water;
    }
};
