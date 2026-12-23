import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode oddEvenList(ListNode head) {
        List<Integer> vals = new ArrayList<>();

        // Step 1: odd positions ki values
        for (ListNode t = head; t != null; t = t.next == null ? null : t.next.next) vals.add(t.val);
        if (head != null)
            // even positions ki values
            for (ListNode t = head.next; t != null; t = t.next == null ? null : t.next.next) vals.add(t.val);
        ListNode t = head;

        for (int v : vals) {   // Step 2: usi order me overwrite
            t.val = v;
            t = t.next;
        }

        return head;
    }
}
