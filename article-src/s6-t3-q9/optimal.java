class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        ListNode fast = head, slow = head;
        for (int i = 0; i < n; i++) fast = fast.next;   // fast is n nodes ahead
        if (fast == null) return head.next;       // n == length: remove the head
        while (fast.next != null) {               // move both until fast is the last node
            fast = fast.next;
            slow = slow.next;
        }
        slow.next = slow.next.next;               // slow is just before the target
        return head;
    }
}
