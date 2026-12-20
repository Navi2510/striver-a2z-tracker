class Solution {
public:
    int sumSubarrayMins(vector<int>& arr) {
        const long long MOD = 1e9 + 7;
        long long sum = 0;
        for (int i = 0; i < (int)arr.size(); i++) {
            int mini = arr[i];
            for (int j = i; j < (int)arr.size(); j++) {    // subarray i..j
                mini = min(mini, arr[j]);
                sum = (sum + mini) % MOD;
            }
        }
        return (int)sum;
    }
};
