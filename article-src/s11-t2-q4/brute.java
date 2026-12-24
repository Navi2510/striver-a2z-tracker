import java.util.*;

class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode mergeKLists(ListNode[] lists) {
        List<Integer> vals = new ArrayList<>();
        for (ListNode h : lists)

            for (ListNode t = h; t != null; t = t.next) vals.add(t.val);   // Step 1: saari values

        Collections.sort(vals);   // Step 2: sort
        ListNode dummy = new ListNode(-1), t = dummy;

        for (int v : vals) {   // Step 3: nayi list banao
            t.next = new ListNode(v);
            t = t.next;
        }
        return dummy.next;
    }
}
