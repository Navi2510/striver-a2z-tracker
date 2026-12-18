class Solution {
public:
    int subarraysWithXorK(vector<int>& a, int k) {
        unordered_map<int, int> freq;                     // prefix xor -> count
        freq[0] = 1;                                      // empty prefix
        int xr = 0, cnt = 0;
        for (int x : a) {
            xr ^= x;                                      // prefix xor up to here
            int need = xr ^ k;                            // earlier prefix that makes xor k
            if (freq.count(need)) cnt += freq[need];
            freq[xr]++;
        }
        return cnt;
    }
};
