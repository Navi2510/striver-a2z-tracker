struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* insertHead(ListNode* head, int val) {
        ListNode* node = new ListNode(val);

        node->next = head;   // Step 1: naya node purane head ko point kare

        return node;   // Step 2: naya node = naya head
    }
};
