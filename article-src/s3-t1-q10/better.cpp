class Solution {
public:
    int missingNumber(vector<int>& a, int N) {
        vector<int> hash(N + 1, 0);       // hash[x] = 1 if x is present
        for (int v : a) {
            hash[v] = 1;
        }
        for (int x = 1; x <= N; x++) {
            if (hash[x] == 0) return x;   // the empty slot
        }
        return -1;
    }
};
