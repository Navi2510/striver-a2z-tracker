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

        ListNode temp = head;   // Step 1: saari values stack me
        while (temp != null) {
            st.push(temp.val);
            temp = temp.next;
        }

        // Step 2: ulti values wapas likho
        temp = head;
        while (temp != null) {
            temp.val = st.pop();
            temp = temp.next;
        }
        return head;
    }
}
