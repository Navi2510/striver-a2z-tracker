import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode sortList(ListNode head) {
        List<Integer> vals = new ArrayList<>();
        for (ListNode t = head; t != null; t = t.next) vals.add(t.val);
        Collections.sort(vals);
        ListNode t = head;
        for (int v : vals) { t.val = v; t = t.next; }   // write sorted values back
        return head;
    }
}
