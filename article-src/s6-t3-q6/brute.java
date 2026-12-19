import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public int lengthOfLoop(ListNode head) {
        Map<ListNode, Integer> firstSeen = new HashMap<>();   // node -> step when first visited
        int timer = 1;
        for (ListNode t = head; t != null; t = t.next, timer++) {
            if (firstSeen.containsKey(t)) return timer - firstSeen.get(t);   // steps between visits
            firstSeen.put(t, timer);
        }
        return 0;
    }
}
