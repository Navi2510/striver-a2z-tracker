class Solution {
public:
    int maxLen(vector<int>& arr) {
        unordered_map<int, int> first;   // prefix sum → pehla index
        int sum = 0, maxi = 0;
        for (int i = 0; i < arr.size(); i++) {
            sum += arr[i];   // Step 1: prefix sum
            if (sum == 0)
                maxi = i + 1;   // shuru se yahan tak 0

            else if (first.count(sum)) {            // Step 2: same prefix pehle mila → beech ka sum 0
                maxi = max(maxi, i - first[sum]);   // length = i - pehla index (5 - 0)
            } else {
                first[sum] = i;   // Step 3: pehli baar → index save
            }
        }

        return maxi;
    }
};
