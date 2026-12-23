class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode sort012(ListNode head) {
        // teen dummy heads
        ListNode zeroD = new ListNode(-1), oneD = new ListNode(-1), twoD = new ListNode(-1);
        ListNode z = zeroD, o = oneD, w = twoD;   // teeno lists ke tails
        for (ListNode t = head; t != null; t = t.next) {
            if (t.val == 0) {   // Step 1: node apni list ke end me
                z.next = t;
                z = t;
            } else if (t.val == 1) {
                o.next = t;
                o = t;
            } else {
                w.next = t;
                w = t;
            }
        }

        z.next = (oneD.next != null) ? oneD.next : twoD.next;   // Step 2: 0s → 1s (1s na hon to 2s)
        o.next = twoD.next;                                     // 1s → 2s
        w.next = null;                                          // list ka end

        // Step 3: pehli non-empty list ka head
        return zeroD.next != null ? zeroD.next : (oneD.next != null ? oneD.next : twoD.next);
    }
}
