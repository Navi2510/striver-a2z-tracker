class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode getIntersectionNode(ListNode headA, ListNode headB) {
        if (headA == null || headB == null) return null;   // koi list khaali
        ListNode a = headA, b = headB;

        while (a != b) {                        // Step 1: jab tak same node nahi
            a = (a == null) ? headB : a.next;   // end pe dusri list pe jump
            b = (b == null) ? headA : b.next;
        }

        return a;   // Step 2: dono lenA+lenB chale → same jagah (ya null)
    }
}
