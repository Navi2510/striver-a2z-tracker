class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    // delete the k-th node (1-based); unchanged if k > length
    public ListNode deleteK(ListNode head, int k) {
        if (head == null) return null;
        if (k == 1) return head.next;
        int cnt = 0;
        ListNode temp = head, prev = null;
        while (temp != null) {
            cnt++;
            if (cnt == k) {
                prev.next = temp.next;            // skip over temp
                break;
            }
            prev = temp;
            temp = temp.next;
        }
        return head;
    }
}
