class Solution {
public:
    double findMedianSortedArrays(vector<int>& a, vector<int>& b) {
        int n1 = a.size(), n2 = b.size(), n = n1 + n2;
        vector<int> merged;
        int i = 0, j = 0;

        // Step 1: dono merge
        while (i < n1 && j < n2) merged.push_back(a[i] <= b[j] ? a[i++] : b[j++]);
        while (i < n1) merged.push_back(a[i++]);
        while (j < n2) merged.push_back(b[j++]);

        if (n % 2 == 1) return merged[n / 2];   // Step 2: odd → beech wala, even → do ka average
        return (merged[n / 2 - 1] + (double)merged[n / 2]) / 2.0;
    }
};
