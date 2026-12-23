struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;   // Step 1: base case: 0/1 node

        ListNode* newHead = reverseList(head->next);   // Step 2: baaki list reverse (4 → 3 → 2)
        ListNode* front = head->next;                  // front (2) ab reversed part ka tail

        front->next = head;     // Step 3: 2 → 1
        head->next = nullptr;   // 1 naya tail
        return newHead;         // naya head 4
    }
};
