class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public int getLength(ListNode head) {
        int cnt = 0;
        ListNode temp = head;
        while (temp != null) {                    // visit every node once
            cnt++;
            temp = temp.next;
        }
        return cnt;
    }
}
