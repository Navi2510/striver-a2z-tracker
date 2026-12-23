class Solution {
public:
    int subarraysWithXorK(vector<int>& a, int k) {
        unordered_map<int, int> freq;

        freq[0] = 1;   // Step 1: empty prefix (XOR 0)
        int xr = 0, cnt = 0;
        for (int x : a) {
            xr ^= x;                                   // Step 2: yahan tak prefix XOR
            int need = xr ^ k;                         // pehle ka prefix jo chahiye: xr ^ k
            if (freq.count(need)) cnt += freq[need];   // utne pieces ka XOR k

            freq[xr]++;   // Step 3: apna prefix count
        }

        return cnt;
    }
};
