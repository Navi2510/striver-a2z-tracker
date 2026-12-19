import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode detectCycle(ListNode head) {
        Set<ListNode> seen = new HashSet<>();
        for (ListNode t = head; t != null; t = t.next) {
            if (seen.contains(t)) return t;       // first node seen twice = loop start
            seen.add(t);
        }
        return null;
    }
}
