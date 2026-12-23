class Solution {
public:
    int search(vector<int>& nums, int target) {
        int low = 0, high = (int)nums.size() - 1;   // Step 1: poora array search space

        while (low <= high) {                   // Step 2: jab tak range khaali nahi
            int mid = low + (high - low) / 2;   // beech ka index (overflow-safe)
            if (nums[mid] == target)
                return mid;   // mil gaya
            else if (nums[mid] < target)
                low = mid + 1;   // mid chhota → target right me → left half hatao
            else
                high = mid - 1;   // mid bada → target left me
        }

        return -1;   // Step 3: range khaali → nahi mila
    }
};
