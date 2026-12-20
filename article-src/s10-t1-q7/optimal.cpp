class Solution {
public:
    int numberOfSubstrings(string s) {
        int last[3] = {-1, -1, -1};                        // last index of a, b, c
        int cnt = 0;
        for (int r = 0; r < (int)s.size(); r++) {
            last[s[r] - 'a'] = r;
            cnt += min({last[0], last[1], last[2]}) + 1;   // starts 0..min all contain a, b, c
        }
        return cnt;
    }
};
