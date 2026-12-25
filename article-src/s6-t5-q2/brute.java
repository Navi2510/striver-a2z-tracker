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

        ListNode temp = head;   // Step 1: length
        while (temp != null) {
            n++;
            temp = temp.next;
        }
        k %= n;   // n rotations = kuch nahi

        for (int r = 0; r < k; r++) {   // Step 2: k baar ek-ek rotate
            temp = head;
            while (temp.next.next != null) temp = temp.next;   // second-last node
            ListNode last = temp.next;
            temp.next = null;
            last.next = head;   // last node front pe
            head = last;
        }

        return head;
    }
}
