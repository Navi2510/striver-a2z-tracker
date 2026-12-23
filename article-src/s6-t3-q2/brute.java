import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode reverseList(ListNode head) {
        Deque<Integer> st = new ArrayDeque<>();

        for (ListNode t = head; t != null; t = t.next) st.push(t.val);   // Step 1: saari values stack me

        // Step 2: ulti values wapas likho
        for (ListNode t = head; t != null; t = t.next) t.val = st.pop();
        return head;
    }
}
