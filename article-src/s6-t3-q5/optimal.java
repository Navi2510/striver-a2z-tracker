class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode detectCycle(ListNode head) {
        ListNode slow = head, fast = head;
        while (fast != null && fast.next != null) {
            slow = slow.next;   // Step 1: slow 1, fast 2 step
            fast = fast.next.next;
            if (slow == fast) {   // loop ke andar mile

                slow = head;   // Step 2: ek pointer head pe wapas

                while (slow != fast) {   // Step 3: dono 1-1 step → start pe milenge
                    slow = slow.next;
                    fast = fast.next;
                }

                return slow;   // loop start
            }
        }

        return null;
    }
}
