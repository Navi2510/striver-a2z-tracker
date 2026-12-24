class Solution {
public:
    vector<int> jobSequencing(vector<int>& deadline, vector<int>& profit) {
        int n = deadline.size(), maxD = 0;
        vector<int> idx(n);
        for (int i = 0; i < n; i++) {
            idx[i] = i;
            maxD = max(maxD, deadline[i]);
        }

        // Step 1: zyada profit wala job pehle
        sort(idx.begin(), idx.end(), [&](int a, int b) {
            return profit[a] > profit[b];
        });
        vector<bool> slot(maxD + 1, false);   // slot[t] = din t bhara hai?
        int count = 0, total = 0;

        // Step 2: job ko deadline wale din ya usse pehle ke sabse aakhri khaali din pe rakho
        for (int i : idx) {
            for (int t = deadline[i]; t >= 1; t--) {
                if (!slot[t]) {
                    slot[t] = true;
                    count++;
                    total += profit[i];
                    break;
                }
            }
        }
        return {count, total};
    }
};
