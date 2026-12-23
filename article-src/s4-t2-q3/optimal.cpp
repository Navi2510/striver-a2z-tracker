class Solution {
    long long hours(vector<int>& piles, int k) {
        long long total = 0;
        for (int p : piles) total += (p + (long long)k - 1) / k;   // ceil(p / k) = (p + k - 1) / k
        return total;
    }

public:
    int minEatingSpeed(vector<int>& piles, int h) {
        int maxPile = 0;   // Step 1: max pile
        for (int p : piles) maxPile = max(maxPile, p);

        int low = 1, high = maxPile, ans = -1;   // Step 2: answer ki range: 1..sabse badi pile

        while (low <= high) {   // Step 3: range pe binary search
            int mid = low + (high - low) / 2;
            int x = mid;
            if (hours(piles, x) <= h) {   // is speed pe h ghante me ho jaata?
                ans = mid;                // chalta hai → save, aur chhota try karo
                high = mid - 1;           // left (chhote) me dhoondo
            } else {
                low = mid + 1;   // nahi chala → bada chahiye
            }
        }

        return ans;   // Step 4
    }
};
