class Solution {
    // total hours to eat all piles at speed k
    long long hours(vector<int>& piles, int k) {
        long long total = 0;
        for (int p : piles) total += (p + (long long) k - 1) / k;   // ceil(p / k)
        return total;
    }
public:
    int minEatingSpeed(vector<int>& piles, int h) {
        int maxPile = 0;
        for (int p : piles) maxPile = max(maxPile, p);
        for (int x = 1; x <= maxPile; x++) {
            if (hours(piles, x) <= h) return x;                       // first value that works
        }
        return -1;
    }
};
