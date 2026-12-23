struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    void deleteNode(ListNode* node) {
        ListNode* nxt = node->next;

        node->val = nxt->val;   // Step 1: agle ki value yahan copy (pichhla node milta nahi)

        node->next = nxt->next;   // Step 2: agla node delete
        delete nxt;
    }
};
