class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode deleteMiddle(ListNode head) {
        if (head == null || head.next == null) return null;
        int n = 0;
        for (ListNode t = head; t != null; t = t.next) n++;
        ListNode t = head;
        for (int i = 1; i < n / 2; i++) t = t.next;     // node before index n/2
        t.next = t.next.next;
        return head;
    }
}
