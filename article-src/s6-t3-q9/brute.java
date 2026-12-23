class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        int len = 0;

        for (ListNode t = head; t != null; t = t.next) len++;   // Step 1: length
        if (n == len) return head.next;                         // head hi target
        ListNode t = head;

        for (int i = 1; i < len - n; i++) t = t.next;   // Step 2: target se pehle wale node tak

        t.next = t.next.next;   // Step 3: target skip
        return head;
    }
}
