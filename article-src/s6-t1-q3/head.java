class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode deleteHead(ListNode head) {
        if (head == null) return null;
        return head.next;                         // second node becomes the head
    }
}
