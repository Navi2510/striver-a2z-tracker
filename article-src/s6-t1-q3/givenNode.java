class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public void deleteNode(ListNode node) {
        node.val = node.next.val;   // Step 1: agle ki value yahan copy (pichhla node milta nahi)

        node.next = node.next.next;   // Step 2: agla node delete
    }
}
