class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode deleteTail(ListNode head) {
        if (head == null || head.next == null) return null;   // 0 or 1 node
        ListNode temp = head;
        while (temp.next.next != null) temp = temp.next;      // stop at the second-last node
        temp.next = null;                         // cut off the last node
        return head;
    }
}
