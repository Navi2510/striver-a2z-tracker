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

        ListNode slow = head, fast = head.next.next;   // Step 1: fast 2 aage → slow ek pehle rukega

        while (fast != null && fast.next != null) {   // Step 2: slow 1, fast 2
            slow = slow.next;
            fast = fast.next.next;
        }

        slow.next = slow.next.next;   // Step 3: middle skip
        return head;
    }
}
