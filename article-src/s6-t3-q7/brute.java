import java.util.*;
class ListNode {
    int val;
    ListNode next;
    ListNode(int val) { this.val = val; }
}

class Solution {
    public boolean isPalindrome(ListNode head) {
        Deque<Integer> st = new ArrayDeque<>();
        for (ListNode t = head; t != null; t = t.next) st.push(t.val);
        for (ListNode t = head; t != null; t = t.next) {
            if (t.val != st.pop()) return false;  // stack gives values from the end
        }
        return true;
    }
}
