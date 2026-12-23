import java.util.*;

class Solution {
    public int trap(int[] height) {
        int n = height.length, water = 0;
        if (n == 0) return 0;
        int[] prefixMax = new int[n], suffixMax = new int[n];

        prefixMax[0] = height[0];   // Step 1: har index tak left ka max
        for (int i = 1; i < n; i++) prefixMax[i] = Math.max(prefixMax[i - 1], height[i]);

        suffixMax[n - 1] = height[n - 1];   // Step 2: har index se right ka max
        for (int i = n - 2; i >= 0; i--) suffixMax[i] = Math.max(suffixMax[i + 1], height[i]);

        // Step 3: har bar pe min(prefix, suffix) - height
        for (int i = 0; i < n; i++) water += Math.min(prefixMax[i], suffixMax[i]) - height[i];
        return water;
    }
}
