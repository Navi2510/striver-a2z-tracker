import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode oddEvenList(ListNode head) {
        List<Integer> vals = new ArrayList<>();
        for (ListNode t = head; t != null; t = t.next == null ? null : t.next.next) vals.add(t.val);   // Step 1: odd positions ki values
        if (head != null)
            for (ListNode t = head.next; t != null; t = t.next == null ? null : t.next.next) vals.add(t.val);   // even positions ki values
        ListNode t = head;
        for (int v : vals) { t.val = v; t = t.next; }   // Step 2: usi order me overwrite
        return head;
    }
}
