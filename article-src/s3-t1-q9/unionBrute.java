import java.util.*;

class Solution {
    public List<Integer> findUnion(int[] a, int[] b) {
        TreeSet<Integer> set = new TreeSet<>();   // unique + sorted
        for (int x : a) set.add(x);
        for (int x : b) set.add(x);
        return new ArrayList<>(set);
    }
}
