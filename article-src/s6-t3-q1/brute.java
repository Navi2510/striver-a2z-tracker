class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode middleNode(ListNode head) {
        int n = 0;

        for (ListNode t = head; t != null; t = t.next) n++;   // Step 1: length gino
        ListNode t = head;

        for (int i = 0; i < n / 2; i++) t = t.next;   // Step 2: n/2 steps chalo
        return t;
    }
}
