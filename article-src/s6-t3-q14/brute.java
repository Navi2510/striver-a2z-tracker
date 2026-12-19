class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    private ListNode reverse(ListNode head) {
        ListNode prev = null;
        while (head != null) { ListNode f = head.next; head.next = prev; prev = head; head = f; }
        return prev;
    }

    public ListNode addOne(ListNode head) {
        head = reverse(head);                     // least significant digit first
        int carry = 1;
        for (ListNode t = head; t != null && carry > 0; t = t.next) {
            int sum = t.val + carry;
            t.val = sum % 10;
            carry = sum / 10;
        }
        head = reverse(head);                     // restore the order
        if (carry > 0) {                          // e.g. 999 + 1
            ListNode n = new ListNode(carry);
            n.next = head;
            head = n;
        }
        return head;
    }
}
