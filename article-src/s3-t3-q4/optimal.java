import java.util.*;

class Solution {
    public List<List<Integer>> fourSum(int[] nums, int target) {
        int n = nums.length;
        int[] a = nums.clone();
        Arrays.sort(a);
        List<List<Integer>> ans = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            if (i > 0 && a[i] == a[i - 1]) continue;
            for (int j = i + 1; j < n; j++) {
                if (j > i + 1 && a[j] == a[j - 1]) continue;
                int k = j + 1, l = n - 1;
                while (k < l) {
                    long sum = (long) a[i] + a[j] + a[k] + a[l];
                    if (sum < target) k++;
                    else if (sum > target) l--;
                    else {
                        ans.add(Arrays.asList(a[i], a[j], a[k], a[l]));
                        k++;
                        l--;
                        while (k < l && a[k] == a[k - 1]) k++;
                        while (k < l && a[l] == a[l + 1]) l--;
                    }
                }
            }
        }
        return ans;
    }
}
