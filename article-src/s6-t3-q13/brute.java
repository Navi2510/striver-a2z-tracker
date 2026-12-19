import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode getIntersectionNode(ListNode a, ListNode b) {
        Set<ListNode> seen = new HashSet<>();
        for (ListNode t = a; t != null; t = t.next) seen.add(t);   // all nodes of list A
        for (ListNode t = b; t != null; t = t.next)
            if (seen.contains(t)) return t;       // first node of B that is also in A
        return null;
    }
}
