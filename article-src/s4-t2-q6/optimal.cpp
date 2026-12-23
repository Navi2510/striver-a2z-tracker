class Solution {
    int daysNeeded(vector<int>& weights, int cap) {
        int d = 1, load = 0;
        for (int w : weights) {
            if (load + w > cap) {   // aaj fit nahi → naya din, ye package wahan
                d++;
                load = w;
            } else load += w;   // aaj ke load me add
        }

        return d;
    }

public:
    int shipWithinDays(vector<int>& weights, int days) {
        int maxW = 0, sum = 0;

        for (int w : weights) {   // Step 1: max aur total
            maxW = max(maxW, w);
            sum += w;
        }

        int low = maxW, high = sum, ans = -1;   // Step 2: answer ki range: max weight .. total

        while (low <= high) {   // Step 3: range pe binary search
            int mid = low + (high - low) / 2;
            int x = mid;
            if (daysNeeded(weights, x) <= days) {   // is capacity se days ke andar?
                ans = mid;                          // chalta hai → save, aur chhota try karo
                high = mid - 1;                     // left (chhote) me dhoondo
            } else {
                low = mid + 1;   // nahi chala → bada chahiye
            }
        }

        return ans;   // Step 4
    }
};
