class Solution {
    int find(vector<int>& nums, int target, bool first) {
        int low = 0, high = (int)nums.size() - 1, ans = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (nums[mid] == target) {   // hit → index save
                ans = mid;
                if (first)
                    high = mid - 1;   // first chahiye → left me aur dhoondo
                else
                    low = mid + 1;   // last chahiye → right me aur
            } else if (nums[mid] < target)
                low = mid + 1;
            else
                high = mid - 1;
        }

        return ans;
    }

public:
    vector<int> searchRange(vector<int>& nums, int target) {
        int first = find(nums, target, true);   // Step 1: pehla occurrence
        if (first == -1) return {-1, -1};       // nahi mila → [-1, -1]

        return {first, find(nums, target, false)};   // Step 2: last occurrence
    }
};
