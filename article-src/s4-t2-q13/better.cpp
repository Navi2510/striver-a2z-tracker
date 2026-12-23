class Solution {
public:
    double findMedianSortedArrays(vector<int>& a, vector<int>& b) {
        int n1 = a.size(), n2 = b.size(), n = n1 + n2;
        int ind2 = n / 2, ind1 = ind2 - 1;   // do middle positions
        int cnt = 0, el1 = -1, el2 = -1;
        int i = 0, j = 0;

        while (i < n1 || j < n2) {   // Step 1: merge jaisa chalo, array mat banao
            int v;
            if (j == n2 || (i < n1 && a[i] <= b[j]))
                v = a[i++];
            else
                v = b[j++];
            if (cnt == ind1) el1 = v;   // pehla middle
            if (cnt == ind2) {          // dusra middle → stop
                el2 = v;
                break;
            }

            cnt++;
        }

        if (n % 2 == 1) return el2;   // Step 2: odd → el2, even → average
        return (el1 + (double)el2) / 2.0;
    }
};
