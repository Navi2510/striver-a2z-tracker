class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode middleNode(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;                     // 1 step
            fast = fast.next.next;                // 2 steps
        }
        return slow;                              // fast reached the end -> slow is in the middle
    }
}
