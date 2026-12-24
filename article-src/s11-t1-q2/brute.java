import java.util.*;

class MinHeap {
    private List<Integer> list = new ArrayList<>();   // hamesha sorted rakhenge

    // Step 1: insert → sahi jagah dhoondo aur wahan daalo (O(n))
    public void insert(int x) {
        int i = 0;
        while (i < list.size() && list.get(i) < x) i++;   // pehla bada element
        list.add(i, x);
    }

    // Step 2: min = sabse pehla element
    public int getMin() {
        return list.isEmpty() ? -1 : list.get(0);
    }

    // Step 3: extract → pehla nikaalo (baaki shift, O(n))
    public int extractMin() {
        return list.isEmpty() ? -1 : list.remove(0);
    }

    public int size() {
        return list.size();
    }
}
