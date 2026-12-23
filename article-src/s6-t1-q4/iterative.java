class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int getLength(ListNode head) {
        int cnt = 0;

        ListNode temp = head;   // Step 1: head ki copy se chalo

        while (temp != null) {   // Step 2: null tak
            cnt++;               // node gina
            temp = temp.next;    // aage
        }

        return cnt;
    }
}
