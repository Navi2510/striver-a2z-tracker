import java.util.*;

class Solution {
    public int pageFaults(int[] pages, int C) {
        List<Integer> mem = new ArrayList<>();   // front = sabse purana use, end = abhi use
        int faults = 0;

        for (int p : pages) {
            // Step 1: memory me hai? (linear search)
            int pos = mem.indexOf(p);
            if (pos != -1) {
                mem.remove(pos);   // hit → end pe le jaayenge
            } else {
                // Step 2: miss → fault; jagah nahi to sabse purana hatao
                faults++;
                if (mem.size() == C) mem.remove(0);
            }

            // Step 3: abhi use hua → end pe
            mem.add(p);
        }
        return faults;
    }
}
