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

        ListNode temp = head;   // Step 1: 0, 1, 2 gino
        while (temp != null) {
            cnt[temp.val]++;
            temp = temp.next;
        }
        temp = head;

        for (int v = 0; v < 3; v++)   // Step 2: order me overwrite
            for (int k = 0; k < cnt[v]; k++) {
                temp.val = v;
                temp = temp.next;
            }
        return head;
    }
}
