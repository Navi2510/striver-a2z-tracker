class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode reverseList(ListNode head) {
        ListNode prev = null, temp = head;   // Step 1: prev null, temp head

        while (temp != null) {            // Step 2: har node pe
            ListNode front = temp.next;   // aage ka raasta save
            temp.next = prev;             // arrow ulto
            prev = temp;                  // prev aage
            temp = front;                 // temp aage
        }

        return prev;   // Step 3: purana tail = naya head
    }
}
