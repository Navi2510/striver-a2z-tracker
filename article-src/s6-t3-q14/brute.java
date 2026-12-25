class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    private ListNode reverse(ListNode head) {
        ListNode prev = null;
        while (head != null) {   // reverse helper
            ListNode f = head.next;
            head.next = prev;
            prev = head;
            head = f;
        }

        return prev;
    }

    public ListNode addOne(ListNode head) {
        head = reverse(head);   // Step 1: reverse → units digit pehle

        int carry = 1;   // Step 2: +1 carry ki tarah
        ListNode temp = head;
        while (temp != null && carry > 0) {
            int sum = temp.val + carry;
            temp.val = sum % 10;   // digit
            carry = sum / 10;      // agla carry
            temp = temp.next;
        }

        head = reverse(head);

        if (carry > 0) {   // Step 3: (wapas reverse ke baad) carry bacha → naya head (999+1)
            ListNode n = new ListNode(carry);
            n.next = head;
            head = n;
        }

        return head;
    }
}
