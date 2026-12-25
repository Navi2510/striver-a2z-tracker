import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public boolean isPalindrome(ListNode head) {
        Deque<Integer> st = new ArrayDeque<>();

        ListNode temp = head;   // Step 1: values stack me
        while (temp != null) {
            st.push(temp.val);
            temp = temp.next;
        }
        temp = head;
        while (temp != null) {
            if (temp.val != st.pop()) return false;   // Step 2: stack end se values deta → compare
            temp = temp.next;
        }

        return true;
    }
}
