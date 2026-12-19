struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;   // 0 or 1 node
        ListNode* newHead = reverseList(head->next);          // reverse everything after head
        ListNode* front = head->next;             // front is now the tail of the reversed part
        front->next = head;                       // attach head after it
        head->next = nullptr;                     // head becomes the new tail
        return newHead;
    }
};
