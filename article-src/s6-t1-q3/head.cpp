struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* deleteHead(ListNode* head) {
        if (head == nullptr) return nullptr;
        ListNode* newHead = head->next;   // dusra node naya head
        delete head;                      // C++: purane node ki memory free
        return newHead;
    }
};
