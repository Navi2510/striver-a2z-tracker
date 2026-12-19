class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    // delete the first node whose value is x
    public ListNode deleteValue(ListNode head, int x) {
        if (head == null) return null;
        if (head.val == x) return head.next;
        ListNode temp = head, prev = null;
        while (temp != null) {
            if (temp.val == x) {
                prev.next = temp.next;            // skip over temp
                break;
            }
            prev = temp;
            temp = temp.next;
        }
        return head;
    }
}
