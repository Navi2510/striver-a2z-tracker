class Solution {
    long long divSum(vector<int>& nums, int d) {
        long long sum = 0;
        for (int v : nums) sum += (v + (long long)d - 1) / d;   // ceil(v / d)
        return sum;
    }

public:
    int smallestDivisor(vector<int>& nums, int threshold) {
        int maxi = 0;   // Step 1: max value
        for (int v : nums) maxi = max(maxi, v);

        for (int x = 1; x <= maxi; x++) {                 // Step 2: d = 1 se try
            if (divSum(nums, x) <= threshold) return x;   // pehla d jo threshold me aaye
        }

        return -1;
    }
};
