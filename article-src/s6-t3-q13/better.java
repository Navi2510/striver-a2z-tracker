class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode getIntersectionNode(ListNode a, ListNode b) {
        int n1 = 0, n2 = 0;

        for (ListNode t = a; t != null; t = t.next) n1++;   // Step 1: dono lengths
        for (ListNode t = b; t != null; t = t.next) n2++;

        while (n1 > n2) {   // Step 2: lambi list ke extra nodes skip
            a = a.next;
            n1--;
        }
        while (n2 > n1) {
            b = b.next;
            n2--;
        }

        while (a != b) {   // Step 3: saath chalo jab tak same node na mile
            a = a.next;
            b = b.next;
        }

        return a;
    }
}
