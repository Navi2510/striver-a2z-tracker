class Solution {
public:
    int sumSubarrayMins(vector<int>& arr) {
        const long long MOD = 1e9 + 7;
        long long sum = 0;

        for (int i = 0; i < (int)arr.size(); i++) {   // Step 1: har start

            int mini = arr[i];   // Step 2: subarray i..j ka running min
            for (int j = i; j < (int)arr.size(); j++) {
                mini = min(mini, arr[j]);
                sum = (sum + mini) % MOD;   // min jodo
            }
        }

        return (int)sum;
    }
};
