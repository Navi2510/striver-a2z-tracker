struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    int getLength(ListNode* head) {
        if (head == nullptr) return 0;            // empty list has length 0
        return 1 + getLength(head->next);         // this node + length of the rest
    }
};
