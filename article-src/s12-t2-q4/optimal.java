import java.util.*;

class Solution {
    public int findPlatform(int[] arr, int[] dep) {
        // Step 1: arrivals aur departures alag alag sort
        Arrays.sort(arr);
        Arrays.sort(dep);
        int i = 0, j = 0, cnt = 0, ans = 0;

        // Step 2: time line pe chalo, jo event pehle wo pehle
        while (i < arr.length) {
            if (arr[i] <= dep[j]) {   // train aayi (same time pe aana pehle)
                cnt++;
                i++;
            } else {   // ek train gayi
                cnt--;
                j++;
            }

            // Step 3: max bheed
            ans = Math.max(ans, cnt);
        }
        return ans;
    }
}
