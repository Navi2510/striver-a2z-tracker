class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode sort012(ListNode head) {
        ListNode zeroD = new ListNode(-1), oneD = new ListNode(-1), twoD = new ListNode(-1);
        ListNode z = zeroD, o = oneD, w = twoD;   // tails of the three lists
        for (ListNode t = head; t != null; t = t.next) {
            if (t.val == 0) { z.next = t; z = t; }
            else if (t.val == 1) { o.next = t; o = t; }
            else { w.next = t; w = t; }
        }
        z.next = (oneD.next != null) ? oneD.next : twoD.next;   // 0s -> 1s (or 2s if no 1s)
        o.next = twoD.next;                       // 1s -> 2s
        w.next = null;                            // end of the list
        return zeroD.next != null ? zeroD.next : (oneD.next != null ? oneD.next : twoD.next);
    }
}
