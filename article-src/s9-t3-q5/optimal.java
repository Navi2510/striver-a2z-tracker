import java.util.*;

class Solution {
    public int trap(int[] height) {
        // Step 1: dono ends pe pointer
        int l = 0, r = height.length - 1, leftMax = 0, rightMax = 0, water = 0;
        while (l < r) {
            if (height[l] <= height[r]) {   // Step 2: left neechi → right me pakki oonchi diwaar
                if (height[l] >= leftMax)
                    leftMax = height[l];   // naya left max
                else
                    water += leftMax - height[l];   // warna paani = leftMax - height
                l++;
            } else {   // right neechi → right side same tarah
                if (height[r] >= rightMax)
                    rightMax = height[r];
                else
                    water += rightMax - height[r];
                r--;
            }
        }

        return water;
    }
}
