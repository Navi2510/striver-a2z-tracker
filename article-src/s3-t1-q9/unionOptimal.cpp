class Solution {
public:
    vector<int> findUnion(vector<int>& a, vector<int>& b) {
        int n = a.size(), m = b.size();

        int i = 0, j = 0;   // Step 1: i a pe, j b pe
        vector<int> res;

        while (i < n && j < m) {   // Step 2: dono me element bache
            if (a[i] <= b[j]) {    // chhota lo (tie pe a)
                // last added ke equal nahi tabhi add (duplicate skip)
                if (res.empty() || res.back() != a[i]) res.push_back(a[i]);
                i++;
            } else {
                if (res.empty() || res.back() != b[j]) res.push_back(b[j]);
                j++;
            }
        }

        while (i < n) {   // Step 3: a ke bache hue
            if (res.empty() || res.back() != a[i]) res.push_back(a[i]);
            i++;
        }
        while (j < m) {   // b ke bache hue
            if (res.empty() || res.back() != b[j]) res.push_back(b[j]);
            j++;
        }

        return res;
    }
};
