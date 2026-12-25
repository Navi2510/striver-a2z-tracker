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

        int cnt = 0;   // Step 1: fast ko n aage
        while (cnt < n) {
            fast = fast.next;
            cnt++;
        }
        if (fast == null) return head.next;             // n == length → head hatao

        while (fast.next != null) {   // Step 2: dono saath, fast last node tak
            fast = fast.next;
            slow = slow.next;
        }

        slow.next = slow.next.next;   // Step 3: slow target se pehle → skip
        return head;
    }
}
