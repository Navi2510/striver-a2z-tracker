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
        // Step 1: phool hi kam → -1
        if ((long long)m * k > (long long)bloomDay.size()) return -1;
        int mini = INT_MAX, maxi = INT_MIN;
        for (int d : bloomDay) {
            mini = min(mini, d);
            maxi = max(maxi, d);
        }

        for (int day = mini; day <= maxi; day++) {           // Step 2: min se max din tak har din try
            if (possible(bloomDay, day, m, k)) return day;   // pehla din jo chale
        }

        return -1;
    }
};
