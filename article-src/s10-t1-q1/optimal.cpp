class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        vector<int> last(256, -1);   // har char ka last index
        int l = 0, best = 0;

        for (int r = 0; r < (int)s.size(); r++) {   // Step 1: r aage badhao
            unsigned char c = s[r];

            if (last[c] >= l) l = last[c] + 1;   // Step 2: c window me pehle tha → l seedha uske baad (jump)
            last[c] = r;                         // last index update

            best = max(best, r - l + 1);   // Step 3: r - l + 1
        }

        return best;
    }
};
