import java.util.*;

class Solution {
    public List<Integer> maxCombinations(int[] a, int[] b, int k) {
        List<Integer> sums = new ArrayList<>();
        for (int x : a)

            for (int y : b) sums.add(x + y);   // Step 1: saare n*n sums

        Collections.sort(sums, Collections.reverseOrder());   // Step 2: bade se chhote

        return new ArrayList<>(sums.subList(0, k));   // Step 3: pehle k
    }
}
