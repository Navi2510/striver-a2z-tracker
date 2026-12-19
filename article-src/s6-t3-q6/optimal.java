class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public int lengthOfLoop(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
            if (slow == fast) {                   // inside the loop
                int cnt = 1;
                ListNode t = slow.next;
                while (t != slow) { cnt++; t = t.next; }   // walk once around
                return cnt;
            }
        }
        return 0;
    }
}
