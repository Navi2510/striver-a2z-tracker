class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public boolean searchKey(ListNode head, int key) {
        if (head == null) return false;           // reached the end: not found
        if (head.val == key) return true;
        return searchKey(head.next, key);         // search the rest
    }
}
