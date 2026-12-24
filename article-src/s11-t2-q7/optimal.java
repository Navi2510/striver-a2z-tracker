import java.util.*;

class Solution {
    public boolean isNStraightHand(int[] hand, int groupSize) {
        if (hand.length % groupSize != 0) return false;
        TreeMap<Integer, Integer> cnt = new TreeMap<>();   // sorted map: card → count

        for (int x : hand) cnt.merge(x, 1, Integer::sum);   // Step 1: count
        while (!cnt.isEmpty()) {
            int start = cnt.firstKey();   // Step 2: sabse chhota card hamesha group ka start
            for (int v = start; v < start + groupSize; v++) {
                Integer c = cnt.get(v);

                if (c == null) return false;   // Step 3: start..start+k-1 me koi missing → false
                if (c == 1) cnt.remove(v);     // count khatam → hatao
                else cnt.put(v, c - 1);
            }
        }
        return true;
    }
}
