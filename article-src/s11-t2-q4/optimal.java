import java.util.*;

class ListNode {
    int val;
    ListNode next;
    ListNode(int val) {
        this.val = val;
    }
}

class Solution {
    public ListNode mergeKLists(ListNode[] lists) {
        PriorityQueue<ListNode> pq = new PriorityQueue<>((a, b) -> a.val - b.val);   // min-heap: har list ka current head
        for (ListNode h : lists)

            if (h != null) pq.add(h);   // Step 1: saare heads heap me
        ListNode dummy = new ListNode(-1), t = dummy;
        while (!pq.isEmpty()) {
            ListNode node = pq.poll();   // Step 2: sabse chhota head nikaalo
            t.next = node;               // answer me jodo
            t = t.next;

            if (node.next != null) pq.add(node.next);   // Step 3: usi list ka agla node heap me
        }
        return dummy.next;
    }
}
