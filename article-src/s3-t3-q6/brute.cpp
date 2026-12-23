class Solution {
public:
    int subarraysWithXorK(vector<int>& a, int k) {
        int n = a.size(), cnt = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            int xr = 0;
            for (int j = i; j < n; j++) {
                xr ^= a[j];           // Step 2: a[i..j] ka XOR
                if (xr == k) cnt++;   // k mila → count
            }
        }

        return cnt;
    }
};
