import java.util.*;

class Solution {
    private void gen(int[] a, boolean[] used, List<Integer> cur, TreeSet<List<Integer>> all) {
        if (cur.size() == a.length) {   // saare permutations banao (recursion)
            all.add(new ArrayList<>(cur));
            return;
        }

        for (int i = 0; i < a.length; i++) {
            if (used[i]) continue;
            used[i] = true;
            cur.add(a[i]);
            gen(a, used, cur, all);
            cur.remove(cur.size() - 1);
            used[i] = false;
        }
    }

    public void nextPermutation(int[] nums) {
        Comparator<List<Integer>> lex = (x, y) -> {
            for (int i = 0; i < x.size(); i++) {
                if (!x.get(i).equals(y.get(i))) return Integer.compare(x.get(i), y.get(i));
            }

            return 0;
        };
        TreeSet<List<Integer>> all = new TreeSet<>(lex);
        gen(nums, new boolean[nums.length], new ArrayList<>(), all);
        List<Integer> cur = new ArrayList<>();
        for (int x : nums) cur.add(x);

        List<Integer> next = all.higher(cur);   // Step 2: current ke baad wala
        if (next == null) next = all.first();   // last tha → pehle pe wrap
        for (int i = 0; i < nums.length; i++) nums[i] = next.get(i);
    }
}
