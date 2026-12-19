struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    // LeetCode 237: only the node to delete is given (it is never the tail)
    void deleteNode(ListNode* node) {
        ListNode* nxt = node->next;
        node->val = nxt->val;                     // copy the next node's value here
        node->next = nxt->next;                   // and delete the next node instead
        delete nxt;
    }
};
