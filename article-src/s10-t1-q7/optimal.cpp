class Solution {
public:
    int numberOfSubstrings(string s) {
        int last[3] = {-1, -1, -1};   // a, b, c ka last index
        int cnt = 0;

        for (int r = 0; r < (int)s.size(); r++) {   // Step 1: har end r
            last[s[r] - 'a'] = r;                   // is char ka last update

            cnt += min({last[0], last[1], last[2]}) + 1;   // Step 2: teeno me sabse purana last = mn
        }

        return cnt;
    }
};
