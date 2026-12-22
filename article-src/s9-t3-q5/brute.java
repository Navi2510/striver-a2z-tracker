import java.util.*;

class Solution {
    public int trap(int[] height) {
        int n = height.length, water = 0;
        for (int i = 0; i < n; i++) {   // Step 1: har bar
            int leftMax = 0, rightMax = 0;
            for (int j = 0; j <= i; j++) leftMax = Math.max(leftMax, height[j]);   // left ka max
            for (int j = i; j < n; j++) rightMax = Math.max(rightMax, height[j]);   // right ka max
            water += Math.min(leftMax, rightMax) - height[i];   // Step 2: min(leftMax, rightMax) - height
        }
        return water;
    }
}
