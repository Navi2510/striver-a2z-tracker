class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        int len = 0;
        for (ListNode t = head; t != null; t = t.next) len++;
        if (n == len) return head.next;           // removing the head
        ListNode t = head;
        for (int i = 1; i < len - n; i++) t = t.next;   // stop at the node before the target
        t.next = t.next.next;
        return head;
    }
}
