import java.util.HashSet;

class Solution {
    public int longestConsecutive(int[] nums) {
        HashSet<Integer> st = new HashSet<>();

        for (int x : nums) st.add(x);   // Step 1: sab set me
        int longest = 0;
        for (int x : st) {
            if (!st.contains(x - 1)) {   // Step 2: x-1 nahi → x run ka start (1)
                int cur = x, cnt = 1;

                while (st.contains(cur + 1)) {   // Step 3: 2, 3, 4 hai → run badhao
                    cur++;
                    cnt++;
                }

                longest = Math.max(longest, cnt);   // best update
            }
        }

        return longest;
    }
}
