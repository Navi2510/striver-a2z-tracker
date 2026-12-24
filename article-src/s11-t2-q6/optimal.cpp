class Solution {
public:
    int leastInterval(vector<char>& tasks, int n) {
        vector<int> cnt(26, 0);

        for (char c : tasks) cnt[c - 'A']++;   // Step 1: har task ka count

        int maxF = *max_element(cnt.begin(), cnt.end());      // Step 2: sabse zyada frequency
        int countMax = count(cnt.begin(), cnt.end(), maxF);   // kitne tasks ki wahi frequency

        int frame = (maxF - 1) * (n + 1) + countMax;   // Step 3: (maxF-1) blocks of (n+1) + last row
        return max(frame, (int)tasks.size());          // idle na bache to bas tasks.size()
    }
};
