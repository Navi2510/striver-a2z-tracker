class Solution {
public:
    int maxMeetings(vector<int>& start, vector<int>& end) {
        int n = start.size();
        vector<int> idx(n);
        for (int i = 0; i < n; i++) idx[i] = i;

        // Step 1: jaldi khatam hone wali meeting pehle
        sort(idx.begin(), idx.end(), [&](int a, int b) {
            return end[a] < end[b];
        });
        int count = 0, lastEnd = -1;

        // Step 2: jo pichhli ke khatam hone ke baad shuru ho, wo lo
        for (int i : idx) {
            if (start[i] > lastEnd) {
                count++;
                lastEnd = end[i];
            }
        }
        return count;
    }
};
