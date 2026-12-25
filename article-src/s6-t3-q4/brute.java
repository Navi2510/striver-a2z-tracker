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
        ListNode temp = head;
        while (temp != null) {
            if (seen.contains(temp)) return true;   // Step 1: ye node pehle dekha → loop

            seen.add(temp);   // Step 2: mark karo
            temp = temp.next;
        }

        return false;   // null aaya → loop nahi
    }
}
