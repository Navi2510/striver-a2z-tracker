class Solution {
public:
    string reverseWords(string s) {
        int n = s.size(), start = 0;   // Step 1: word ka start
        for (int i = 0; i <= n; i++) {
            if (i == n || s[i] == ' ') {   // Step 2: space ya end → word start..i-1 poora

                reverse(s.begin() + start, s.begin() + i);   // Step 3: us word ko two pointers se ulta
                start = i + 1;                               // agla word space ke baad
            }
        }

        return s;
    }
};
