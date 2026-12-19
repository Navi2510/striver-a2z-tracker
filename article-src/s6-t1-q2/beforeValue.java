class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    // insert val just before the first node whose value is x
    public ListNode insertBeforeValue(ListNode head, int val, int x) {
        if (head == null) return null;
        if (head.val == x) {                      // x is at the head: new head
            ListNode node = new ListNode(val);
            node.next = head;
            return node;
        }
        ListNode temp = head;
        while (temp.next != null) {
            if (temp.next.val == x) {             // look one node ahead
                ListNode node = new ListNode(val);
                node.next = temp.next;
                temp.next = node;
                break;
            }
            temp = temp.next;
        }
        return head;                              // x not found: unchanged
    }
}
