class Solution {
public:
    int kthElement(vector<int>& a, vector<int>& b, int k) {
        int n1 = a.size(), n2 = b.size();
        vector<int> merged;
        int i = 0, j = 0;

        // Step 1: merge
        while (i < n1 && j < n2) merged.push_back(a[i] <= b[j] ? a[i++] : b[j++]);
        while (i < n1) merged.push_back(a[i++]);
        while (j < n2) merged.push_back(b[j++]);

        return merged[k - 1];   // Step 2: k 1-based hai
    }
};
