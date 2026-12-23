class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode deleteK(ListNode head, int k) {
        if (head == null) return null;
        if (k == 1) return head.next;   // k = 1 → head delete
        int cnt = 0;
        ListNode temp = head, prev = null;

        while (temp != null) {   // Step 1: prev aur temp saath chalo
            cnt++;
            if (cnt == k) {   // temp = k-th node

                prev.next = temp.next;   // Step 2: prev temp ko skip kare
                break;
            }

            prev = temp;   // dono aage
            temp = temp.next;
        }

        return head;
    }
}
