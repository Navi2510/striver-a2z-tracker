class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int getLength(ListNode head) {
        if (head == null) return 0;        // base case: khaali list = 0
        return 1 + getLength(head.next);   // ye node + baaki ki length
    }
}
