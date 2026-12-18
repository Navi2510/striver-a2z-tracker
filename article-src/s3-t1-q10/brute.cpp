class Solution {
public:
    int missingNumber(vector<int>& a, int N) {
        for (int x = 1; x <= N; x++) {    // try every candidate
            bool found = false;
            for (int v : a) {
                if (v == x) {
                    found = true;
                    break;
                }
            }
            if (!found) return x;
        }
        return -1;                        // never reached for valid input
    }
};
