class Solution {
public:
    int findMin(vector<int>& nums) {
        int low = 0, high = (int)nums.size() - 1, ans = INT_MAX;

        while (low <= high) {   // Step 1: binary search
            int mid = low + (high - low) / 2;

            if (nums[low] <= nums[high]) {   // Step 2: poori range sorted → pehla hi minimum → stop
                ans = min(ans, nums[low]);
                break;
            }

            if (nums[low] <= nums[mid]) {   // Step 3: left half sorted → uska min nums[low] candidate
                ans = min(ans, nums[low]);
                low = mid + 1;   // left half hatao, right me dhoondo
            } else {             // right half sorted → uska min nums[mid] candidate
                ans = min(ans, nums[mid]);
                high = mid - 1;   // right half hatao
            }
        }

        return ans;
    }
};
