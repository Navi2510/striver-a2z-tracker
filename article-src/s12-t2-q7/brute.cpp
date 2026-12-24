class Solution {
public:
    int solve(vector<int>& bt) {
        int n = bt.size();
        vector<bool> done(n, false);
        long long time = 0, wait = 0;

        // Step 1: har baar bacha hua sabse chhota job chalao
        for (int k = 0; k < n; k++) {
            int best = -1;
            for (int i = 0; i < n; i++) {
                if (!done[i] && (best == -1 || bt[i] < bt[best])) best = i;
            }

            // Step 2: ye job ab tak ka time wait kar chuka
            wait += time;
            time += bt[best];
            done[best] = true;
        }

        // Step 3: average (floor)
        return wait / n;
    }
};
