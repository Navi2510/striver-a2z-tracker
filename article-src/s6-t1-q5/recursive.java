class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean searchKey(ListNode head, int key) {
        if (head == null) return false;     // base case: end → nahi mila
        if (head.val == key) return true;   // is node pe mila
        return searchKey(head.next, key);   // baaki list me dhoondo
    }
}
