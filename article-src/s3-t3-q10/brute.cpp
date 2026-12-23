class Solution {
public:
    long long numberOfInversions(vector<int>& a) {
        int n = a.size();
        long long cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har pair (i, j), i < j
            for (int j = i + 1; j < n; j++) {
                if (a[i] > a[j]) cnt++;   // pehle bada, baad me chhota → inversion
            }
        }

        return cnt;
    }
};
