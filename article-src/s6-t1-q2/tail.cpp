struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* insertTail(ListNode* head, int val) {
        ListNode* node = new ListNode(val);
        if (head == nullptr) return node;   // khaali list → node hi head
        ListNode* temp = head;

        while (temp->next != nullptr) temp = temp->next;   // Step 1: last node tak chalo

        temp->next = node;   // Step 2: last ke baad jodo
        return head;
    }
};
