class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    private ListNode reverse(ListNode head) {
        ListNode prev = null;
        while (head != null) {   // reverse helper
            ListNode f = head.next;
            head.next = prev;
            prev = head;
            head = f;
        }

        return prev;
    }

    private ListNode kthNode(ListNode temp, int k) {
        k--;
        while (temp != null && k > 0) {   // temp se k-th node
            temp = temp.next;
            k--;
        }

        return temp;
    }

    public ListNode reverseKGroup(ListNode head, int k) {
        ListNode temp = head, prevLast = null;   // Step 1: temp = group start, prevLast = pichhle group ka tail
        while (temp != null) {
            ListNode kth = kthNode(temp, k);   // Step 2: group ka k-th node
            if (kth == null) {                 // k se kam bache → waisa hi jodo, stop
                if (prevLast != null) prevLast.next = temp;
                break;
            }

            ListNode nextGroup = kth.next;   // agla group yaad
            kth.next = null;                 // group alag

            reverse(temp);   // Step 3: reverse → temp tail, kth head
            if (temp == head)
                head = kth;   // pehla group → naya head
            else
                prevLast.next = kth;   // pichhla group is group se jode

            prevLast = temp;   // Step 4: aage badho
            temp = nextGroup;
        }

        return head;
    }
}
