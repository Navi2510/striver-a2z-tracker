class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode sort012(ListNode head) {
        int[] cnt = new int[3];

        for (ListNode t = head; t != null; t = t.next) cnt[t.val]++;   // Step 1: 0, 1, 2 gino
        ListNode t = head;

        for (int v = 0; v < 3; v++)   // Step 2: order me overwrite
            for (int k = 0; k < cnt[v]; k++) {
                t.val = v;
                t = t.next;
            }
        return head;
    }
}
