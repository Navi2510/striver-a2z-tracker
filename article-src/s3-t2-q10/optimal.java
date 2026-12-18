import java.util.HashSet;

class Solution {
    public int longestConsecutive(int[] nums) {
        HashSet<Integer> st = new HashSet<>();
        for (int x : nums) st.add(x);
        int longest = 0;
        for (int x : st) {
            if (!st.contains(x - 1)) {                         // x starts a run
                int cur = x, cnt = 1;
                while (st.contains(cur + 1)) {
                    cur++;
                    cnt++;
                }
                longest = Math.max(longest, cnt);
            }
        }
        return longest;
    }
}
