struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* insertTail(ListNode* head, int val) {
        ListNode* node = new ListNode(val);
        if (head == nullptr) return node;         // empty list: node becomes the head
        ListNode* temp = head;
        while (temp->next != nullptr) temp = temp->next;   // stop at the last node
        temp->next = node;
        return head;
    }
};
