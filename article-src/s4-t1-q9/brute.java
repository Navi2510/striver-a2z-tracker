class Solution {
    public boolean search(int[] nums, int target) {
        for (int v : nums)
            if (v == target) return true;   // linear search
        return false;
    }
}
