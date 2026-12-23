class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean hasCycle(ListNode head) {
        ListNode slow = head, fast = head;   // Step 1: dono head pe
        while (fast != null && fast.next != null) {
            slow = slow.next;   // slow 1, fast 2 step
            fast = fast.next.next;

            if (slow == fast) return true;   // Step 2: mile → loop
        }

        return false;   // fast end pe → loop nahi
    }
}
