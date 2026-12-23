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

    public boolean isPalindrome(ListNode head) {
        if (head == null || head.next == null) return true;   // 0/1 node → palindrome
        ListNode slow = head, fast = head;

        while (fast.next != null && fast.next.next != null) {   // Step 1: slow pehle half ke end pe
            slow = slow.next;
            fast = fast.next.next;
        }

        ListNode second = reverse(slow.next);   // Step 2: second half reverse
        ListNode a = head, b = second;
        boolean ok = true;
        while (b != null) {
            if (a.val != b.val) {   // Step 3: dono halves compare
                ok = false;
                break;
            }

            a = a.next;
            b = b.next;
        }

        slow.next = reverse(second);   // Step 4: list wapas theek
        return ok;
    }
}
