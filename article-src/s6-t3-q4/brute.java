import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean hasCycle(ListNode head) {
        Set<ListNode> seen = new HashSet<>();   // node references store (values nahi)
        for (ListNode t = head; t != null; t = t.next) {
            if (seen.contains(t)) return true;   // Step 1: ye node pehle dekha → loop

            seen.add(t);   // Step 2: mark karo
        }

        return false;   // null aaya → loop nahi
    }
}
