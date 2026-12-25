class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    private ListNode merge(ListNode a, ListNode b) {
        ListNode dummy = new ListNode(-1), temp = dummy;   // merge: dummy se answer banao
        while (a != null && b != null) {
            if (a.val <= b.val) {   // chhota node jodo
                temp.next = a;
                a = a.next;
            } else {
                temp.next = b;
                b = b.next;
            }

            temp = temp.next;
        }

        temp.next = (a != null) ? a : b;   // bacha hua seedha jodo
        return dummy.next;
    }

    private ListNode findMiddle(ListNode head) {
        ListNode slow = head, fast = head.next;   // pehla middle (fast ek aage)
        while (fast != null && fast.next != null) {
            slow = slow.next;
            fast = fast.next.next;
        }

        return slow;
    }

    public ListNode sortList(ListNode head) {
        if (head == null || head.next == null) return head;   // Step 1: base case: 0/1 node

        ListNode mid = findMiddle(head);   // Step 2: middle dhoondo
        ListNode right = mid.next;
        mid.next = null;   // do lists me todo

        ListNode left = sortList(head);   // Step 3: dono half sort
        right = sortList(right);

        return merge(left, right);   // Step 4: merge
    }
}
