struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* getIntersectionNode(ListNode* headA, ListNode* headB) {
        if (headA == nullptr || headB == nullptr) return nullptr;
        ListNode* a = headA;
        ListNode* b = headB;
        while (a != b) {
            a = (a == nullptr) ? headB : a->next; // at the end, jump to the other list
            b = (b == nullptr) ? headA : b->next;
        }
        return a;                                 // both travelled lenA + lenB: same place
    }
};
