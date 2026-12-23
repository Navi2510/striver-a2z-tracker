import java.util.*;

class Solution {
    public int totalFruit(int[] fruits) {
        Map<Integer, Integer> cnt = new HashMap<>();   // type → window me count
        int l = 0, best = 0;

        for (int r = 0; r < fruits.length; r++) {   // Step 1: fruit add
            cnt.merge(fruits[r], 1, Integer::sum);

            while (cnt.size() > 2) {   // Step 2: 2 se zyada types → left se hatao
                cnt.merge(fruits[l], -1, Integer::sum);
                if (cnt.get(fruits[l]) == 0) cnt.remove(fruits[l]);   // count 0 → type gayab
                l++;
            }

            best = Math.max(best, r - l + 1);   // Step 3: best update
        }

        return best;
    }
}
