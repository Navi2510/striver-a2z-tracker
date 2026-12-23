class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode deleteTail(ListNode head) {
        if (head == null || head.next == null) return null;   // 0 ya 1 node → khaali
        ListNode temp = head;

        while (temp.next.next != null) temp = temp.next;   // Step 1: second-last node tak

        temp.next = null;   // Step 2: last ko kaat do
        return head;
    }
}
