class Solution {
    long long hours(vector<int>& piles, int k) {
        long long total = 0;
        for (int p : piles) total += (p + (long long)k - 1) / k;   // ceil(p / k) = (p + k - 1) / k
        return total;
    }

public:
    int minEatingSpeed(vector<int>& piles, int h) {
        int maxPile = 0;   // Step 1: sabse badi pile = max speed
        for (int p : piles) maxPile = max(maxPile, p);

        for (int x = 1; x <= maxPile; x++) {      // Step 2: speed 1 se try
            if (hours(piles, x) <= h) return x;   // pehli speed jo h me khatam kare
        }

        return -1;
    }
};
