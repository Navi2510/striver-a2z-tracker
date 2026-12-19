class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public ListNode reverseList(ListNode head) {
        ListNode prev = null, temp = head;
        while (temp != null) {
            ListNode front = temp.next;           // 1. remember the rest
            temp.next = prev;                     // 2. flip the arrow
            prev = temp;                          // 3. move prev forward
            temp = front;                         // 4. move temp forward
        }
        return prev;                              // prev is the old tail = new head
    }
}
