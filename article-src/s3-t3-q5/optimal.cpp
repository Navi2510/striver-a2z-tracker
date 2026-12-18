class Solution {
public:
    int maxLen(vector<int>& arr) {
        unordered_map<int, int> first;                    // prefix sum -> first index
        int sum = 0, maxi = 0;
        for (int i = 0; i < arr.size(); i++) {
            sum += arr[i];
            if (sum == 0) maxi = i + 1;                   // whole prefix sums to 0
            else if (first.count(sum)) {                  // same prefix seen before
                maxi = max(maxi, i - first[sum]);
            } else {
                first[sum] = i;
            }
        }
        return maxi;
    }
};
