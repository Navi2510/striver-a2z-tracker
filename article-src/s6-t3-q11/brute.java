import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode sortList(ListNode head) {
        List<Integer> vals = new ArrayList<>();

        // Step 1: values copy
        ListNode temp = head;
        while (temp != null) {
            vals.add(temp.val);
            temp = temp.next;
        }

        Collections.sort(vals);   // Step 2: sort
        temp = head;

        for (int v : vals) {   // Step 3: wapas likho
            temp.val = v;
            temp = temp.next;
        }

        return head;
    }
}
