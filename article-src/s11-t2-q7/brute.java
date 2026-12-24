import java.util.*;

class Solution {
    public boolean isNStraightHand(int[] hand, int groupSize) {
        if (hand.length % groupSize != 0) return false;   // barabar groups ban hi nahi sakte
        List<Integer> cards = new ArrayList<>();
        for (int x : hand) cards.add(x);

        Collections.sort(cards);   // Step 1: sort
        while (!cards.isEmpty()) {
            int start = cards.remove(0);   // Step 2: sabse chhota card se group shuru
            for (int v = start + 1; v < start + groupSize; v++) {
                int idx = cards.indexOf(v);    // Step 3: agla consecutive card dhoondo
                if (idx == -1) return false;   // nahi mila → group nahi banega
                cards.remove(idx);
            }
        }
        return true;
    }
}
