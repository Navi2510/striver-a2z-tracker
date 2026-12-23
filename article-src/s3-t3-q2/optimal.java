import java.util.*;

class Solution {
    public List<Integer> majorityElement(int[] nums) {
        // do candidates + unke votes
        int cnt1 = 0, cnt2 = 0, el1 = Integer.MIN_VALUE, el2 = Integer.MIN_VALUE;
        for (int x : nums) {
            if (cnt1 == 0 && x != el2) {   // Step 1: slot 1 khaali → naya candidate
                cnt1 = 1;
                el1 = x;
            } else if (cnt2 == 0 && x != el1) {   // slot 2 khaali → naya candidate
                cnt2 = 1;
                el2 = x;
            } else if (x == el1)
                cnt1++;   // same → vote for
            else if (x == el2)
                cnt2++;
            else {   // dono se alag → dono ka ek vote cancel
                cnt1--;
                cnt2--;
            }
        }

        cnt1 = 0;   // Step 2: candidates verify karo (dobara gino)
        cnt2 = 0;
        for (int x : nums) {
            if (x == el1)
                cnt1++;
            else if (x == el2)
                cnt2++;
        }

        List<Integer> ls = new ArrayList<>();

        int mini = nums.length / 3 + 1;   // Step 3: n/3 se zyada wale hi answer
        if (cnt1 >= mini) ls.add(el1);
        if (cnt2 >= mini) ls.add(el2);
        Collections.sort(ls);
        return ls;
    }
}
