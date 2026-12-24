import java.util.*;

class KthLargest {
    private int k;
    private List<Integer> list = new ArrayList<>();

    public KthLargest(int k, int[] nums) {
        this.k = k;
        for (int x : nums) list.add(x);
    }

    public int add(int val) {
        list.add(val);   // Step 1: list me jodo

        Collections.sort(list, Collections.reverseOrder());   // Step 2: bade se chhote sort

        return list.get(k - 1);   // Step 3: k-th
    }
}
