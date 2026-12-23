import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode getIntersectionNode(ListNode a, ListNode b) {
        Set<ListNode> seen = new HashSet<>();

        for (ListNode t = a; t != null; t = t.next) seen.add(t);   // Step 1: A ke saare nodes set me
        for (ListNode t = b; t != null; t = t.next)

            if (seen.contains(t)) return t;   // Step 2: B ka pehla node jo set me ho
        return null;
    }
}
