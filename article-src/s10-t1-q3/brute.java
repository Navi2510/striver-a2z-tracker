import java.util.*;

class Solution {
    public int totalFruit(int[] fruits) {
        int n = fruits.length, best = 0;

        for (int i = 0; i < n; i++) {   // Step 1: har start
            Set<Integer> types = new HashSet<>();
            for (int j = i; j < n; j++) {
                types.add(fruits[j]);

                if (types.size() > 2) break;        // Step 2: teesra type → stop
                best = Math.max(best, j - i + 1);   // length update
            }
        }

        return best;
    }
}
