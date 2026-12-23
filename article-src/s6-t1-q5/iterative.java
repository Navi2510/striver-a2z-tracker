class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean searchKey(ListNode head, int key) {
        ListNode temp = head;

        while (temp != null) {                  // Step 1: har node
            if (temp.val == key) return true;   // mila
            temp = temp.next;
        }

        return false;   // Step 2: end tak nahi mila
    }
}
