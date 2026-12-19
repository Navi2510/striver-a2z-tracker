struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        ListNode* fast = head;
        ListNode* slow = head;
        for (int i = 0; i < n; i++) fast = fast->next;  // fast is n nodes ahead
        if (fast == nullptr) { ListNode* nh = head->next; delete head; return nh; }   // remove head
        while (fast->next != nullptr) {           // move both until fast is the last node
            fast = fast->next;
            slow = slow->next;
        }
        ListNode* del = slow->next;               // slow is just before the target
        slow->next = del->next;
        delete del;
        return head;
    }
};
