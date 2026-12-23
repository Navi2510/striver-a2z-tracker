class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode rotateRight(ListNode head, int k) {
        if (head == null || head.next == null) return head;   // 0/1 node
        int n = 0;

        for (ListNode t = head; t != null; t = t.next) n++;   // Step 1: length
        k %= n;                                               // n rotations = kuch nahi

        for (int r = 0; r < k; r++) {   // Step 2: k baar ek-ek rotate
            ListNode t = head;
            while (t.next.next != null) t = t.next;   // second-last node
            ListNode last = t.next;
            t.next = null;
            last.next = head;   // last node front pe
            head = last;
        }

        return head;
    }
}
