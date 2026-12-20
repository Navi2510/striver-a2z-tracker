class Solution {
public:
    int numberOfSubstrings(string s) {
        int n = s.size(), cnt = 0;
        for (int i = 0; i < n; i++) {
            int seen[3] = {0, 0, 0};
            for (int j = i; j < n; j++) {
                seen[s[j] - 'a'] = 1;
                if (seen[0] + seen[1] + seen[2] == 3) {    // s[i..j] has a, b, c
                    cnt += n - j;                          // so does every longer one from i
                    break;
                }
            }
        }
        return cnt;
    }
};
