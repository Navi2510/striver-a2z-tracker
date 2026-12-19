class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    // LeetCode 237: only the node to delete is given (it is never the tail)
    public void deleteNode(ListNode node) {
        node.val = node.next.val;                 // copy the next node's value here
        node.next = node.next.next;               // and delete the next node instead
    }
}
