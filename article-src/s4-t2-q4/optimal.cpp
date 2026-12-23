class Solution {
    bool possible(vector<int>& bloomDay, int day, int m, int k) {
        int cnt = 0, bouquets = 0;
        for (int d : bloomDay) {
            if (d <= day)
                cnt++;   // khil gaya → run badhao
            else {       // run toota → run/k bouquets
                bouquets += cnt / k;
                cnt = 0;
            }
        }

        bouquets += cnt / k;   // last run bhi gino
        return bouquets >= m;
    }

public:
    int minDays(vector<int>& bloomDay, int m, int k) {
        // Step 1: phool kam → -1
        if ((long long)m * k > (long long)bloomDay.size()) return -1;
        int low = INT_MAX, high = INT_MIN;
        for (int d : bloomDay) {
            low = min(low, d);
            high = max(high, d);
        }

        int ans = -1;   // Step 2: answer ki range: min..max din

        while (low <= high) {   // Step 3: range pe binary search
            int mid = low + (high - low) / 2;
            if (possible(bloomDay, mid, m, k)) {   // is din tak m bouquet ban jaate?
                ans = mid;                         // chalta hai → save, aur chhota try karo
                high = mid - 1;                    // left (chhote) me dhoondo
            } else {
                low = mid + 1;   // nahi chala → bada chahiye
            }
        }

        return ans;   // Step 4
    }
};
