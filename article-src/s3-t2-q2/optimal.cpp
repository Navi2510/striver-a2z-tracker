class Solution {
public:
    void sortColors(vector<int>& nums) {
        int low = 0, mid = 0, high = (int)nums.size() - 1;   // Step 1: [0..low-1]=0, [low..mid-1]=1, [mid..high]=unknown, [high+1..]=2

        while (mid <= high) {       // Step 2: unknown khatam hone tak
            if (nums[mid] == 0) {   // 0 → left zone me swap, dono aage
                swap(nums[low], nums[mid]);
                low++;
                mid++;
            } else if (nums[mid] == 1) {   // 1 → sahi jagah, sirf mid aage
                mid++;
            } else {
                swap(nums[mid], nums[high]);
                high--;   // 2 → right zone me; mid nahi badha kyunki aayi value unchecked
            }
        }
    }
};
