import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public boolean hasCycle(ListNode head) {
        Set<ListNode> seen = new HashSet<>();     // stores node references, not values
        for (ListNode t = head; t != null; t = t.next) {
            if (seen.contains(t)) return true;    // visited this node before -> loop
            seen.add(t);
        }
        return false;                             // reached null -> no loop
    }
}
