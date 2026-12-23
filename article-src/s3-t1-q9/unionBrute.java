import java.util.*;

class Solution {
    public List<Integer> findUnion(int[] a, int[] b) {
        TreeSet<Integer> set = new TreeSet<>();

        for (int x : a) set.add(x);   // Step 1: dono arrays set me → unique + sorted
        for (int x : b) set.add(x);

        return new ArrayList<>(set);   // Step 2: set → list
    }
}
