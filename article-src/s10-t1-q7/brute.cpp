class Solution {
public:
    int numberOfSubstrings(string s) {
        int n = s.size(), cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int seen[3] = {0, 0, 0};
            for (int j = i; j < n; j++) {
                seen[s[j] - 'a'] = 1;   // char mark

                if (seen[0] + seen[1] + seen[2] == 3) {   // Step 2: a, b, c sab mil gaye
                    cnt += n - j;                         // is start se har lamba substring bhi valid
                    break;
                }
            }
        }

        return cnt;
    }
};
