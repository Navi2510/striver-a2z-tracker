class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode rotateRight(ListNode head, int k) {
        if (head == null || head.next == null) return head;
        int n = 0;
        for (ListNode t = head; t != null; t = t.next) n++;
        k %= n;                                   // n rotations change nothing
        for (int r = 0; r < k; r++) {             // rotate by one, k times
            ListNode t = head;
            while (t.next.next != null) t = t.next;   // second-last node
            ListNode last = t.next;
            t.next = null;
            last.next = head;                     // last node moves to the front
            head = last;
        }
        return head;
    }
}
