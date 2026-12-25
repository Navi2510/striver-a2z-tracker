class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode removeNthFromEnd(ListNode head, int n) {
        int len = 0;

        ListNode temp = head;   // Step 1: length
        while (temp != null) {
            len++;
            temp = temp.next;
        }
        if (n == len) return head.next;   // head hi target
        temp = head;

        int cnt = 1;   // Step 2: target se pehle wale node tak
        while (cnt < len - n) {
            temp = temp.next;
            cnt++;
        }

        temp.next = temp.next.next;   // Step 3: target skip
        return head;
    }
}
