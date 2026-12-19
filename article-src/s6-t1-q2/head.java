class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode insertHead(ListNode head, int val) {
        ListNode node = new ListNode(val);
        node.next = head;                         // new node points to the old head
        return node;                              // new node is the new head
    }
}
