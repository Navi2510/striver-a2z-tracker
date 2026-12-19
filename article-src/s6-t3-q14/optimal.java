class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    // returns the carry produced by this node and everything after it
    private int helper(ListNode t) {
        if (t == null) return 1;                  // the +1 enters at the very end
        int carry = helper(t.next);
        int sum = t.val + carry;
        t.val = sum % 10;
        return sum / 10;
    }

    public ListNode addOne(ListNode head) {
        int carry = helper(head);
        if (carry > 0) {                          // a new leading digit
            ListNode n = new ListNode(carry);
            n.next = head;
            return n;
        }
        return head;
    }
}
