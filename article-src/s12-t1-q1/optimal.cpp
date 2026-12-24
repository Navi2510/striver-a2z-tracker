class Solution {
public:
    int findContentChildren(vector<int>& g, vector<int>& s) {
        // Step 1: dono sort
        sort(g.begin(), g.end());
        sort(s.begin(), s.end());
        int l = 0, r = 0;   // l = cookie, r = bachcha

        // Step 2: cookie fit ho to bachcha khush, warna agla cookie
        while (l < (int)s.size() && r < (int)g.size()) {
            if (s[l] >= g[r]) r++;   // ye bachcha khush
            l++;                     // cookie use ho gaya ya chhota tha
        }

        // Step 3: kitne bachche aage badhe = khush bachche
        return r;
    }
};
