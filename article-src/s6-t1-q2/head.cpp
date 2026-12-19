struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* insertHead(ListNode* head, int val) {
        ListNode* node = new ListNode(val);
        node->next = head;                        // new node points to the old head
        return node;                              // new node is the new head
    }
};
