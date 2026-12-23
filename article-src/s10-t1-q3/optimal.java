import java.util.*;

class Solution {
    public int totalFruit(int[] fruits) {
        Map<Integer, Integer> cnt = new HashMap<>();
        int l = 0, best = 0;

        for (int r = 0; r < fruits.length; r++) {   // Step 1: fruit add
            cnt.merge(fruits[r], 1, Integer::sum);

            if (cnt.size() > 2) {   // Step 2: invalid → l sirf ek step
                cnt.merge(fruits[l], -1, Integer::sum);
                if (cnt.get(fruits[l]) == 0) cnt.remove(fruits[l]);   // count 0 → type hatao
                l++;
            }

            if (cnt.size() <= 2) best = Math.max(best, r - l + 1);   // Step 3: valid ho tabhi best
        }

        return best;
    }
}
