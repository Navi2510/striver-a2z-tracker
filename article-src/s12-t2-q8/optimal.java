import java.util.*;

class Solution {
    public int pageFaults(int[] pages, int C) {
        LinkedHashSet<Integer> mem = new LinkedHashSet<>();   // insertion order = use order, O(1) ops
        int faults = 0;

        for (int p : pages) {
            // Step 1: hit → hata ke end pe daalenge
            if (mem.contains(p)) {
                mem.remove(p);
            } else {
                // Step 2: miss → fault; full ho to sabse purana (pehla) hatao
                faults++;
                if (mem.size() == C) mem.remove(mem.iterator().next());
            }

            // Step 3: abhi use hua → end pe
            mem.add(p);
        }
        return faults;
    }
}
