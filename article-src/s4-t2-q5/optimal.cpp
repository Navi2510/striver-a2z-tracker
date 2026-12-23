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

        int low = 1, high = maxi, ans = -1;   // Step 2: answer ki range: 1..max(nums)

        while (low <= high) {   // Step 3: range pe binary search
            int mid = low + (high - low) / 2;
            int x = mid;
            if (divSum(nums, x) <= threshold) {   // is d pe sum threshold ke andar?
                ans = mid;                        // chalta hai → save, aur chhota try karo
                high = mid - 1;                   // left (chhote) me dhoondo
            } else {
                low = mid + 1;   // nahi chala → bada chahiye
            }
        }

        return ans;   // Step 4
    }
};
