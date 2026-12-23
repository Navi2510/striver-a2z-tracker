class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode reverseList(ListNode head) {
        if (head == null || head.next == null) return head;   // Step 1: base case: 0/1 node

        ListNode newHead = reverseList(head.next);   // Step 2: baaki list reverse (4 → 3 → 2)
        ListNode front = head.next;                  // front (2) ab reversed part ka tail

        front.next = head;   // Step 3: 2 → 1
        head.next = null;    // 1 naya tail
        return newHead;      // naya head 4
    }
}
