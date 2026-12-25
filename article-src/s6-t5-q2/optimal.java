class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode rotateRight(ListNode head, int k) {
        if (head == null || head.next == null || k == 0) return head;   // khaali/1 node/k=0
        int len = 1;
        ListNode tail = head;

        while (tail.next != null) {   // Step 1: tail aur length
            tail = tail.next;
            len++;
        }

        k %= len;   // extra rotations hatao
        if (k == 0) return head;

        tail.next = head;   // Step 2: circle banao
        ListNode newTail = head;

        int cnt = 1;   // Step 3: (len-k)-th node = naya tail
        while (cnt < len - k) {
            newTail = newTail.next;
            cnt++;
        }
        ListNode newHead = newTail.next;                            // uske baad wala naya head

        newTail.next = null;   // Step 4: circle todo
        return newHead;
    }
}
