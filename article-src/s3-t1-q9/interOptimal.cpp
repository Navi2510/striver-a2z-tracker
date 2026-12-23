class Solution {
public:
    vector<int> findIntersection(vector<int>& a, vector<int>& b) {
        int i = 0, j = 0;   // Step 1: dono ke start pe
        vector<int> res;
        while (i < a.size() && j < b.size()) {
            if (a[i] < b[j]) {   // Step 2: a[i] chhota → match nahi ho sakta → i++
                i++;
            } else if (b[j] < a[i]) {   // b[j] chhota → j++
                j++;
            } else {
                res.push_back(a[i]);   // equal → common, dono aage
                i++;
                j++;
            }
        }

        return res;
    }
};
