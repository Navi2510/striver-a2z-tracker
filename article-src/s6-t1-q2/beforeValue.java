class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode insertBeforeValue(ListNode head, int val, int x) {
        if (head == null) return null;
        if (head.val == x) {   // x head pe → naya head
            ListNode node = new ListNode(val);
            node.next = head;
            return node;
        }

        ListNode temp = head;

        while (temp.next != null) {     // Step 1: ek node aage dekhte chalo
            if (temp.next.val == x) {   // agla node x hai
                ListNode node = new ListNode(val);

                node.next = temp.next;   // Step 2: naya node x ko point kare
                temp.next = node;        // temp naye ko point kare
                break;
            }

            temp = temp.next;
        }

        return head;
    }
}
