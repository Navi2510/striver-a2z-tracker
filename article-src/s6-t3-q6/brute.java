import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int lengthOfLoop(ListNode head) {
        Map<ListNode, Integer> firstSeen = new HashMap<>();   // node → pehli baar kis step pe
        int timer = 1;
        for (ListNode t = head; t != null; t = t.next, timer++) {
            // Step 1: dobara mila → steps ka farak = loop length
            if (firstSeen.containsKey(t)) return timer - firstSeen.get(t);
            firstSeen.put(t, timer);   // pehli baar → step save
        }

        return 0;
    }
}
