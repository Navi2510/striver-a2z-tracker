import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode sortList(ListNode head) {
        List<Integer> vals = new ArrayList<>();

        // Step 1: values copy
        for (ListNode t = head; t != null; t = t.next) vals.add(t.val);

        Collections.sort(vals);   // Step 2: sort
        ListNode t = head;

        for (int v : vals) {   // Step 3: wapas likho
            t.val = v;
            t = t.next;
        }

        return head;
    }
}
