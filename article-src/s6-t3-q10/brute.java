class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode deleteMiddle(ListNode head) {
        if (head == null || head.next == null) return null;   // ek node → khaali
        int n = 0;

        for (ListNode t = head; t != null; t = t.next) n++;   // Step 1: length
        ListNode t = head;

        for (int i = 1; i < n / 2; i++) t = t.next;   // Step 2: middle se pehle wala

        t.next = t.next.next;   // Step 3: middle skip
        return head;
    }
}
