class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode middleNode(ListNode head) {
        int n = 0;

        ListNode temp = head;   // Step 1: length gino
        while (temp != null) {
            n++;
            temp = temp.next;
        }
        temp = head;

        int cnt = 0;   // Step 2: n/2 steps chalo
        while (cnt < n / 2) {
            temp = temp.next;
            cnt++;
        }
        return temp;
    }
}
