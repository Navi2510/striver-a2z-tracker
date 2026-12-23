class Solution {
public:
    int missingNumber(vector<int>& a, int N) {
        vector<int> hash(N + 1, 0);   // hash[x] = 1 matlab x present
        for (int v : a) {
            hash[v] = 1;   // Step 1: jo hai unko mark
        }

        for (int x = 1; x <= N; x++) {
            if (hash[x] == 0) return x;   // Step 2: khaali slot = missing
        }

        return -1;
    }
};
