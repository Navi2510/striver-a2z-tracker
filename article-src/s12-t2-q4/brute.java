import java.util.*;

class Solution {
    public int findPlatform(int[] arr, int[] dep) {
        int n = arr.length, ans = 0;

        // Step 1: har train ke aane ke time pe kitni trains station pe hain
        for (int i = 0; i < n; i++) {
            int count = 0;
            for (int j = 0; j < n; j++) {
                if (arr[j] <= arr[i] && arr[i] <= dep[j]) count++;   // j us time station pe hai
            }

            // Step 2: sabse zyada bheed = platforms
            ans = Math.max(ans, count);
        }
        return ans;
    }
}
