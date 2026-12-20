class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        vector<int> last(256, -1);                         // last index where each char was seen
        int l = 0, best = 0;
        for (int r = 0; r < (int)s.size(); r++) {
            unsigned char c = s[r];
            if (last[c] >= l) l = last[c] + 1;             // jump l past the previous copy of c
            last[c] = r;
            best = max(best, r - l + 1);
        }
        return best;
    }
};
