class Solution {
public:
    void mergeArrays(vector<long long>& a, vector<long long>& b) {
        int n = a.size(), m = b.size();
        vector<long long> c(n + m);
        int i = 0, j = 0, k = 0;

        while (i < n && j < m) {   // Step 1: normal merge third array c me
            if (a[i] <= b[j])
                c[k++] = a[i++];
            else
                c[k++] = b[j++];
        }
        while (i < n) c[k++] = a[i++];   // bache hue copy
        while (j < m) c[k++] = b[j++];
        for (int t = 0; t < n + m; t++) {
            if (t < n)

                a[t] = c[t];   // Step 2: pehle n a me, baaki b me
            else
                b[t - n] = c[t];
        }
    }
};
