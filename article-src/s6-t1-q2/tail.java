class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode insertTail(ListNode head, int val) {
        ListNode node = new ListNode(val);
        if (head == null) return node;            // empty list: node becomes the head
        ListNode temp = head;
        while (temp.next != null) temp = temp.next;   // stop at the last node
        temp.next = node;
        return head;
    }
}
