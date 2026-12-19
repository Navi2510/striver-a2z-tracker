class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode oddEvenList(ListNode head) {
        if (head == null || head.next == null) return head;
        ListNode odd = head, even = head.next, evenHead = head.next;
        while (even != null && even.next != null) {
            odd.next = odd.next.next;             // link odd to the next odd
            even.next = even.next.next;           // link even to the next even
            odd = odd.next;
            even = even.next;
        }
        odd.next = evenHead;                      // odd list followed by even list
        return head;
    }
}
