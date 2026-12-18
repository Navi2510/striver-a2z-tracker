class Solution {
    private void reverse(int[] a, int l, int r) {
        while (l < r) {
            int t = a[l]; a[l] = a[r]; a[r] = t;
            l++;
            r--;
        }
    }

    public void nextPermutation(int[] nums) {
        int n = nums.length, ind = -1;
        for (int i = n - 2; i >= 0; i--) {                     // 1. find the break point
            if (nums[i] < nums[i + 1]) {
                ind = i;
                break;
            }
        }
        if (ind == -1) {                                       // last permutation: wrap around
            reverse(nums, 0, n - 1);
            return;
        }
        for (int i = n - 1; i > ind; i--) {                    // 2. smallest element > nums[ind] on the right
            if (nums[i] > nums[ind]) {
                int t = nums[i]; nums[i] = nums[ind]; nums[ind] = t;
                break;
            }
        }
        reverse(nums, ind + 1, n - 1);                         // 3. make the right part smallest
    }
}
