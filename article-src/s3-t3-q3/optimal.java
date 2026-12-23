import java.util.*;

class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
        int n = nums.length;
        int[] a = nums.clone();

        Arrays.sort(a);   // Step 1: sort: [-4,-1,-1,0,1,2]
        List<List<Integer>> ans = new ArrayList<>();
        for (int i = 0; i < n; i++) {
            if (i > 0 && a[i] == a[i - 1]) continue;   // same pehli value → skip

            int j = i + 1, k = n - 1;   // Step 2: baaki do ke liye two pointers
            while (j < k) {
                int sum = a[i] + a[j] + a[k];
                if (sum < 0)
                    j++;   // sum kam → bada chahiye
                else if (sum > 0)
                    k--;   // sum zyada → chhota chahiye
                else {
                    ans.add(Arrays.asList(a[i], a[j], a[k]));   // sum 0 → triplet save
                    j++;
                    k--;

                    while (j < k && a[j] == a[j - 1]) j++;   // Step 3: duplicate j skip
                    while (j < k && a[k] == a[k + 1]) k--;   // duplicate k skip
                }
            }
        }

        return ans;
    }
}
