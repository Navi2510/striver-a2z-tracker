class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode rotateRight(ListNode head, int k) {
        if (head == null || head.next == null || k == 0) return head;
        int len = 1;
        ListNode tail = head;
        while (tail.next != null) { tail = tail.next; len++; }
        k %= len;
        if (k == 0) return head;
        tail.next = head;                         // make it a circle
        ListNode newTail = head;
        for (int i = 1; i < len - k; i++) newTail = newTail.next;   // (len - k)-th node
        ListNode newHead = newTail.next;
        newTail.next = null;                      // break the circle
        return newHead;
    }
}
