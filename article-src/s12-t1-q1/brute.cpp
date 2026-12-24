class Solution {
public:
    int findContentChildren(vector<int>& g, vector<int>& s) {
        // Step 1: bachche chhote greed se pehle
        sort(g.begin(), g.end());
        vector<bool> used(s.size(), false);
        int count = 0;

        // Step 2: har bachche ke liye sabse chhota fit cookie dhoondo
        for (int greed : g) {
            int best = -1;
            for (int j = 0; j < (int)s.size(); j++) {
                if (!used[j] && s[j] >= greed && (best == -1 || s[j] < s[best])) best = j;   // chhota par kaafi
            }

            // Step 3: mila to use karo
            if (best != -1) {
                used[best] = true;
                count++;
            }
        }
        return count;
    }
};
