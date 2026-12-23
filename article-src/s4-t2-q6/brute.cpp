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

        for (int w : weights) {   // Step 1: range: max weight .. total
            maxW = max(maxW, w);
            sum += w;
        }

        for (int x = maxW; x <= sum; x++) {                 // Step 2: har capacity try
            if (daysNeeded(weights, x) <= days) return x;   // pehli jo days me ho jaaye
        }

        return -1;
    }
};
