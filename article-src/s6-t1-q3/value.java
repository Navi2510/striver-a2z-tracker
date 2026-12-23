class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode deleteValue(ListNode head, int x) {
        if (head == null) return null;
        if (head.val == x) return head.next;   // x head pe
        ListNode temp = head, prev = null;

        while (temp != null) {   // Step 1: x dhoondo
            if (temp.val == x) {
                prev.next = temp.next;   // Step 2: skip karke delete
                break;
            }

            prev = temp;   // dono aage
            temp = temp.next;
        }

        return head;
    }
}
