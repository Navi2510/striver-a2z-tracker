class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        if (headA == null || headB == null) return null;
        ListNode a = headA, b = headB;
        while (a != b) {
            a = (a == null) ? headB : a.next;     // at the end, jump to the other list
            b = (b == null) ? headA : b.next;
        }
        return a;                                 // both travelled lenA + lenB: same place
    }
}
