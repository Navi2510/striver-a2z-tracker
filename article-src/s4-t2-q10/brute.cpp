class Solution {
    int parts(vector<int>& nums, int maxSum) {
        int cnt = 1;
        long long cur = 0;
        for (int v : nums) {
            if (cur + v <= maxSum)
                cur += v;   // limit ke andar → isi part me
            else {          // limit cross → naya part
                cnt++;
                cur = v;
            }
        }

        return cnt;
    }

public:
    int splitArray(vector<int>& nums, int k) {
        int maxi = 0, sum = 0;

        for (int v : nums) {   // Step 1: range: max element .. total
            maxi = max(maxi, v);
            sum += v;
        }

        for (int x = maxi; x <= sum; x++) {      // Step 2: har limit try
            if (parts(nums, x) <= k) return x;   // pehli limit jisme k parts kaafi
        }

        return maxi;
    }
};
