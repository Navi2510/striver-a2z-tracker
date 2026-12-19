struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* deleteHead(ListNode* head) {
        if (head == nullptr) return nullptr;
        ListNode* newHead = head->next;           // second node becomes the head
        delete head;                              // free the old head (C++)
        return newHead;
    }
};
