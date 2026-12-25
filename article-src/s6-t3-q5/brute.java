import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode detectCycle(ListNode head) {
        Set<ListNode> seen = new HashSet<>();
        ListNode temp = head;
        while (temp != null) {
            if (seen.contains(temp)) return temp;   // Step 1: pehla node jo dobara dikhe = start
            seen.add(temp);                         // mark
            temp = temp.next;
        }

        return null;
    }
}
