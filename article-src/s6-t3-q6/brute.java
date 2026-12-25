import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public int lengthOfLoop(ListNode head) {
        Map<ListNode, Integer> firstSeen = new HashMap<>();   // node → pehli baar kis step pe
        int timer = 1;
        ListNode temp = head;
        while (temp != null) {
            // Step 1: dobara mila → steps ka farak = loop length
            if (firstSeen.containsKey(temp)) return timer - firstSeen.get(temp);
            firstSeen.put(temp, timer);   // pehli baar → step save
            temp = temp.next;
            timer++;
        }

        return 0;
    }
}
