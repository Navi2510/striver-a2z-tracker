class Solution {
public:
    int maxMeetings(vector<int>& start, vector<int>& end) {
        int n = start.size();
        vector<bool> used(n, false);
        int count = 0, lastEnd = -1;

        // Step 1: har round me, jo meeting free time ke baad shuru ho aur sabse jaldi khatam ho, wo lo
        while (true) {
            int best = -1;
            for (int i = 0; i < n; i++) {
                if (!used[i] && start[i] > lastEnd && (best == -1 || end[i] < end[best])) best = i;
            }

            // Step 2: koi nahi mili → ruk jao
            if (best == -1) break;

            // Step 3: meeting lo, room free hone ka time update
            used[best] = true;
            count++;
            lastEnd = end[best];
        }
        return count;
    }
};
