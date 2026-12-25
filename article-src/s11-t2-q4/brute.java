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
        for (ListNode h : lists) {
            ListNode temp = h;   // Step 1: saari values
            while (temp != null) {
                vals.add(temp.val);
                temp = temp.next;
            }
        }

        Collections.sort(vals);   // Step 2: sort
        ListNode dummy = new ListNode(-1), temp = dummy;

        for (int v : vals) {   // Step 3: nayi list banao
            temp.next = new ListNode(v);
            temp = temp.next;
        }
        return dummy.next;
    }
}
