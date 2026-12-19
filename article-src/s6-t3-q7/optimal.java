class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    private ListNode reverse(ListNode head) {
        ListNode prev = null;
        while (head != null) { ListNode f = head.next; head.next = prev; prev = head; head = f; }
        return prev;
    }

    public boolean isPalindrome(ListNode head) {
        if (head == null || head.next == null) return true;
        ListNode slow = head, fast = head;
        while (fast.next != null && fast.next.next != null) {   // slow stops at the end of the 1st half
            slow = slow.next;
            fast = fast.next.next;
        }
        ListNode second = reverse(slow.next);     // reverse the second half
        ListNode a = head, b = second;
        boolean ok = true;
        while (b != null) {
            if (a.val != b.val) { ok = false; break; }
            a = a.next; b = b.next;
        }
        slow.next = reverse(second);              // restore the list
        return ok;
    }
}
