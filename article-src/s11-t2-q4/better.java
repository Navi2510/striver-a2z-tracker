import java.util.*;

class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    // do sorted lists merge (merge sort wala merge)
    private ListNode merge(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(-1), t = dummy;
        while (a != null && b != null) {
            if (a.val <= b.val) {   // chhota node jodo
                t.next = a;
                a = a.next;
            } else {
                t.next = b;
                b = b.next;
            }
            t = t.next;
        }
        t.next = (a != null) ? a : b;   // bacha hua seedha jodo
        return dummy.next;
    }

    public ListNode mergeKLists(ListNode[] lists) {
        ListNode res = null;

        for (ListNode h : lists) res = merge(res, h);   // Step 1: ek-ek list result me merge
        return res;
    }
}
