class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode oddEvenList(ListNode head) {
        if (head == null || head.next == null) return head;   // 0/1 node → same

        ListNode odd = head, even = head.next, evenHead = head.next;   // Step 1: odd, even aur even list ka head save

        while (even != null && even.next != null) {   // Step 2: relink
            odd.next = odd.next.next;                 // odd → agla odd
            even.next = even.next.next;               // even → agla even
            odd = odd.next;
            even = even.next;
        }

        odd.next = evenHead;   // Step 3: odd list ke baad even list
        return head;
    }
}
