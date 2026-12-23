class Solution {
    public void sortColors(int[] nums) {
        int low = 0, mid = 0, high = nums.length - 1;   // Step 1: [0..low-1]=0, [low..mid-1]=1, [mid..high]=unknown, [high+1..]=2

        while (mid <= high) {       // Step 2: unknown khatam hone tak
            if (nums[mid] == 0) {   // 0 → left zone me swap, dono aage
                int t = nums[low];
                nums[low] = nums[mid];
                nums[mid] = t;
                low++;
                mid++;
            } else if (nums[mid] == 1) {   // 1 → sahi jagah, sirf mid aage
                mid++;
            } else {
                int t = nums[mid];
                nums[mid] = nums[high];
                nums[high] = t;
                high--;   // 2 → right zone me; mid nahi badha kyunki aayi value unchecked
            }
        }
    }
}
