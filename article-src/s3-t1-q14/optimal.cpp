class Solution {
public:
    int longestSubarray(vector<int>& a, long long k) {
        map<long long, int> preSumMap;   // prefix sum → pehla index jahan mila
        long long sum = 0;
        int maxLen = 0;
        for (int i = 0; i < a.size(); i++) {
            sum += a[i];                                 // Step 1: i tak prefix sum
            if (sum == k) maxLen = max(maxLen, i + 1);   // shuru se i tak hi k

            long long rem = sum - k;   // Step 2: pehle (sum - k) mila tha to beech ka part = k
            if (preSumMap.find(rem) != preSumMap.end()) {
                maxLen = max(maxLen, i - preSumMap[rem]);   // length = i - us index
            }

            if (preSumMap.find(sum) == preSumMap.end()) {   // Step 3: sirf pehli baar save (sabse left = sabse lamba)
                preSumMap[sum] = i;
            }
        }

        return maxLen;
    }
};
