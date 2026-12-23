class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        ListNode fast = head, slow = head;

        for (int i = 0; i < n; i++) fast = fast.next;   // Step 1: fast ko n aage
        if (fast == null) return head.next;             // n == length → head hatao

        while (fast.next != null) {   // Step 2: dono saath, fast last node tak
            fast = fast.next;
            slow = slow.next;
        }

        slow.next = slow.next.next;   // Step 3: slow target se pehle → skip
        return head;
    }
}
