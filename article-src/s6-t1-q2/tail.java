class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode insertTail(ListNode head, int val) {
        ListNode node = new ListNode(val);
        if (head == null) return node;   // khaali list → node hi head
        ListNode temp = head;

        while (temp.next != null) temp = temp.next;   // Step 1: last node tak chalo

        temp.next = node;   // Step 2: last ke baad jodo
        return head;
    }
}
