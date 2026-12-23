class Solution {
    private void reverse(int[] a, int l, int r) {
        while (l < r) {
            int t = a[l];
            a[l] = a[r];
            a[r] = t;
            l++;
            r--;
        }
    }

    public void nextPermutation(int[] nums) {
        int n = nums.length, ind = -1;

        for (int i = n - 2; i >= 0; i--) {   // Step 1: right se pehla dip dhoondo (3 < 5 → index 1)
            if (nums[i] < nums[i + 1]) {     // break point mila
                ind = i;
                break;
            }
        }

        if (ind == -1) {   // koi dip nahi → last permutation → poora reverse
            reverse(nums, 0, n - 1);
            return;
        }

        for (int i = n - 1; i > ind; i--) {   // Step 2: right me nums[ind] se bada sabse chhota (4)
            if (nums[i] > nums[ind]) {
                int t = nums[i];   // swap: [1,4,5,3,2]
                nums[i] = nums[ind];
                nums[ind] = t;
                break;
            }
        }

        reverse(nums, ind + 1, n - 1);   // Step 3: tail reverse → sabse chhota: [1,4,2,3,5]
    }
}
