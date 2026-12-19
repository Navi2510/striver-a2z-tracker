class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    private ListNode merge(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(-1), t = dummy;
        while (a != null && b != null) {
            if (a.val <= b.val) { t.next = a; a = a.next; }
            else { t.next = b; b = b.next; }
            t = t.next;
        }
        t.next = (a != null) ? a : b;             // attach what is left
        return dummy.next;
    }

    // middle for splitting: the first middle in even-length lists
    private ListNode findMiddle(ListNode head) {
        ListNode slow = head, fast = head.next;
        while (fast != null && fast.next != null) { slow = slow.next; fast = fast.next.next; }
        return slow;
    }

    public ListNode sortList(ListNode head) {
        if (head == null || head.next == null) return head;
        ListNode mid = findMiddle(head);
        ListNode right = mid.next;
        mid.next = null;                          // split into two lists
        ListNode left = sortList(head);
        right = sortList(right);
        return merge(left, right);
    }
}
