import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode oddEvenList(ListNode head) {
        List<Integer> vals = new ArrayList<>();
        if (head == null || head.next == null) return head;

        // Step 1: odd positions ki values (1st, 3rd, 5th …) — do-do kadam
        ListNode temp = head;
        while (temp != null && temp.next != null) {
            vals.add(temp.val);
            temp = temp.next.next;
        }
        if (temp != null) vals.add(temp.val);   // odd length → aakhri node bacha

        // even positions ki values (2nd, 4th …)
        temp = head.next;
        while (temp != null && temp.next != null) {
            vals.add(temp.val);
            temp = temp.next.next;
        }
        if (temp != null) vals.add(temp.val);

        // Step 2: usi order me overwrite
        temp = head;
        int i = 0;
        while (temp != null) {
            temp.val = vals.get(i);
            i++;
            temp = temp.next;
        }

        return head;
    }
}
