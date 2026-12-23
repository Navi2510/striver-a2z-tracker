class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode middleNode(ListNode head) {
        ListNode slow = head, fast = head;   // Step 1: dono head pe

        while (fast != null && fast.next != null) {   // Step 2: fast end tak
            slow = slow.next;                         // slow 1 step
            fast = fast.next.next;                    // fast 2 step
        }

        return slow;   // Step 3: fast end pe → slow beech me
    }
}
