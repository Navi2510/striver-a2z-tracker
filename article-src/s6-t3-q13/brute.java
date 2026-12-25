import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode getIntersectionNode(ListNode a, ListNode b) {
        Set<ListNode> seen = new HashSet<>();

        ListNode temp = a;   // Step 1: A ke saare nodes set me
        while (temp != null) {
            seen.add(temp);
            temp = temp.next;
        }
        temp = b;
        while (temp != null) {
            if (seen.contains(temp)) return temp;   // Step 2: B ka pehla node jo set me ho
            temp = temp.next;
        }
        return null;
    }
}
