class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    private int helper(ListNode t) {
        if (t == null) return 1;      // base case: end pe +1 aata
        int carry = helper(t.next);   // pehle baaki list ka carry
        int sum = t.val + carry;
        t.val = sum % 10;   // is node ka digit
        return sum / 10;    // aage (left) carry
    }

    public ListNode addOne(ListNode head) {
        int carry = helper(head);   // Step 1: poori list pe

        if (carry > 0) {   // Step 2: carry bacha → naya leading digit
            ListNode n = new ListNode(carry);
            n.next = head;
            return n;
        }

        return head;
    }
}
