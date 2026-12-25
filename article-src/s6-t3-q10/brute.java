class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode deleteMiddle(ListNode head) {
        if (head == null || head.next == null) return null;   // ek node → khaali
        int n = 0;

        ListNode temp = head;   // Step 1: length
        while (temp != null) {
            n++;
            temp = temp.next;
        }
        temp = head;

        int cnt = 1;   // Step 2: middle se pehle wala
        while (cnt < n / 2) {
            temp = temp.next;
            cnt++;
        }

        temp.next = temp.next.next;   // Step 3: middle skip
        return head;
    }
}
