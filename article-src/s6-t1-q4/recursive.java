class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public int getLength(ListNode head) {
        if (head == null) return 0;               // empty list has length 0
        return 1 + getLength(head.next);          // this node + length of the rest
    }
}
