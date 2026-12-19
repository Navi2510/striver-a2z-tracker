class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode reverseList(ListNode head) {
        if (head == null || head.next == null) return head;   // 0 or 1 node: already reversed
        ListNode newHead = reverseList(head.next);            // reverse everything after head
        ListNode front = head.next;               // front is now the tail of the reversed part
        front.next = head;                        // attach head after it
        head.next = null;                         // head becomes the new tail
        return newHead;
    }
}
