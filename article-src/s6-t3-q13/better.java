class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode getIntersectionNode(ListNode a, ListNode b) {
        int n1 = 0, n2 = 0;
        for (ListNode t = a; t != null; t = t.next) n1++;
        for (ListNode t = b; t != null; t = t.next) n2++;
        while (n1 > n2) { a = a.next; n1--; }     // skip the extra nodes of the longer list
        while (n2 > n1) { b = b.next; n2--; }
        while (a != b) { a = a.next; b = b.next; }    // walk together
        return a;                                 // meeting node, or null
    }
}
