class Solution {
public:
    int longestSubarray(vector<int>& a, long long k) {
        map<long long, int> preSumMap;        // prefix sum -> first index
        long long sum = 0;
        int maxLen = 0;
        for (int i = 0; i < a.size(); i++) {
            sum += a[i];
            if (sum == k) maxLen = max(maxLen, i + 1);   // whole prefix
            long long rem = sum - k;
            if (preSumMap.find(rem) != preSumMap.end()) {   // a[idx+1..i] sums to k
                maxLen = max(maxLen, i - preSumMap[rem]);
            }
            if (preSumMap.find(sum) == preSumMap.end()) {   // keep the leftmost index
                preSumMap[sum] = i;
            }
        }
        return maxLen;
    }
};
