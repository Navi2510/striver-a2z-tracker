class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    private ListNode reverse(ListNode head) {
        ListNode prev = null;
        while (head != null) { ListNode f = head.next; head.next = prev; prev = head; head = f; }
        return prev;
    }

    private ListNode kthNode(ListNode t, int k) {   // k-th node starting from t (1-based)
        k--;
        while (t != null && k > 0) { t = t.next; k--; }
        return t;
    }

    public ListNode reverseKGroup(ListNode head, int k) {
        ListNode temp = head, prevLast = null;
        while (temp != null) {
            ListNode kth = kthNode(temp, k);
            if (kth == null) {                    // fewer than k nodes left: keep as is
                if (prevLast != null) prevLast.next = temp;
                break;
            }
            ListNode nextGroup = kth.next;
            kth.next = null;                      // cut this group off
            reverse(temp);                        // temp is now the group's tail, kth its head
            if (temp == head) head = kth;         // first group gives the new head
            else prevLast.next = kth;             // link previous group to this one
            prevLast = temp;
            temp = nextGroup;
        }
        return head;
    }
}
